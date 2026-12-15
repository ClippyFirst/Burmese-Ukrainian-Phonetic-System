const ONES = ["သုည", "တစ်", "နှစ်", "သုံး", "လေး", "ငါး", "ခြောက်", "ခုနှစ်", "ရှစ်", "ကိုး"];
const SCALES = [[100000000000000n,"ကောဋိ"],[10000000n,"ကုဋေ"],[1000000n,"သန်း"],[100000n,"သိန်း"],[10000n,"သောင်း"],[1000n,"ထောင်"]];

export class NumericContextRequired extends Error {
  constructor(message) { super(message); this.name = "NumericContextRequired"; this.code = "NUMERIC_CONTEXT_REQUIRED"; }
}

function cardinal(value) {
  if (value < 10n) return ONES[Number(value)];
  if (value === 10n) return "ဆယ်";
  if (value < 20n) return "ဆယ့်" + cardinal(value - 10n);
  if (value < 100n) return cardinal(value / 10n) + "ဆယ်" + (value % 10n ? cardinal(value % 10n) : "");
  if (value < 1000n) {
    const quotient = value / 100n, remainder = value % 100n;
    return cardinal(quotient) + (remainder ? "ရာ့" : "ရာ") + (remainder ? cardinal(remainder) : "");
  }
  for (const [scale, word] of SCALES) {
    if (value >= scale) {
      const quotient = value / scale, remainder = value % scale;
      const suffix = scale === 1000n && remainder ? "ထောင့်" : word;
      return cardinal(quotient) + suffix + (remainder ? cardinal(remainder) : "");
    }
  }
  throw new NumericContextRequired("number exceeds the pinned Burmese CLDR spellout range");
}

function asciiDigits(value) {
  const families = new Set();
  let output = "";
  for (const char of value) {
    const cp = char.codePointAt(0);
    if (cp >= 48 && cp <= 57) { families.add("ascii"); output += char; }
    else if (cp >= 0x1040 && cp <= 0x1049) { families.add("myanmar"); output += String(cp - 0x1040); }
    else if (/\p{Nd}/u.test(char)) throw new NumericContextRequired("only ASCII and Myanmar digits are supported");
    else if (/\p{N}/u.test(char)) throw new NumericContextRequired("non-decimal numeral requires an explicit reading mode");
    else output += char;
  }
  if (families.size > 1) throw new NumericContextRequired("mixed digit scripts require an explicit reading mode");
  return output;
}

export function spelloutBurmeseCardinal(token) {
  const raw = String(token ?? "").trim();
  if (!raw) throw new TypeError("expected a numeric token");
  const negative = raw.startsWith("-");
  const value = asciiDigits(negative ? raw.slice(1) : raw);
  if (!/^(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d+)?$/u.test(value)) {
    throw new NumericContextRequired("date, time, range, identifier or malformed numeric notation requires an explicit reading mode");
  }
  const [integerPart, fraction] = value.split(".");
  let integer;
  try { integer = BigInt(integerPart.replace(/,/gu, "")); } catch { throw new NumericContextRequired("invalid cardinal integer"); }
  if (integer >= 1000000000000000000n) throw new NumericContextRequired("number exceeds the pinned Burmese CLDR spellout range");
  let result = cardinal(integer);
  if (fraction !== undefined) result += "ဒသမ" + cardinal(BigInt(fraction));
  return (negative ? "အနုတ်" : "") + result;
}


function expandNumericTokens(text, spellout) {
  const source = String(text ?? "");
  const left = String.raw`(?<![\p{L}\p{M}\p{N}_])`;
  const right = String.raw`(?![\p{L}\p{M}\p{N}_])`;
  const cardinalLeft = String.raw`(?<![\p{L}\p{M}\p{N}_-])`;
  const protectedPatterns = [
    { pattern: new RegExp(left + String.raw`[+-]?\p{Nd}+(?:\s*(?:[/:-]|[–—])\s*\p{Nd}+)+` + right, "gu"), reason: "date_time_range_or_version" },
    { pattern: new RegExp(left + String.raw`\p{Nd}+-[\p{L}][\p{L}\p{M}\p{N}_-]*` + right, "gu"), reason: "hyphenated_identifier" },
    { pattern: new RegExp(left + String.raw`\p{Nd}+(?:\.\p{Nd}+){2,}` + right, "gu"), reason: "version" },
    { pattern: new RegExp(left + String.raw`(?:https?://|www\.)\S+` + right, "giu"), reason: "url" },
    { pattern: new RegExp(left + String.raw`[\p{L}\p{N}._%+-]+@[\p{L}\p{N}.-]+(?:\.[A-Za-z]{2,})?` + right, "giu"), reason: "email_or_handle" },
    { pattern: new RegExp(left + String.raw`@[A-Za-z0-9_]+` + right, "gu"), reason: "social_handle" },
    { pattern: new RegExp(left + String.raw`#\p{Nd}+` + right, "gu"), reason: "hashtag_or_identifier" },
    { pattern: new RegExp(left + String.raw`(?:USD|EUR|GBP|LAK|MMK|KHR|THB|JPY|CNY|VND)\s*\p{Nd}+(?:,\p{Nd}{3})*(?:\.\p{Nd}+)?` + right, "giu"), reason: "currency_code" },
    { pattern: new RegExp(left + String.raw`\p{Nd}+(?:\.\p{Nd}+)?(?:st|nd|rd|th)` + right, "giu"), reason: "ordinal" },
    { pattern: new RegExp(left + String.raw`\p{Nd}+(?:\.\p{Nd}+)?(?:kg|km|cm|mm|mg|ml|lb|oz|°c|°f)` + right, "giu"), reason: "measurement_unit" },
    { pattern: new RegExp(left + String.raw`\p{Nd}+\s*[+*/=]\s*\p{Nd}+` + right, "gu"), reason: "mathematical_expression" },
    { pattern: new RegExp(left + String.raw`(?:[$€£¥]\s*\p{Nd}+(?:,\p{Nd}{3})*(?:\.\p{Nd}+)?|\p{Nd}+(?:,\p{Nd}{3})*(?:\.\p{Nd}+)?\s*[%‰])` + right, "gu"), reason: "currency_or_percentage" },
  ];
  const protectedSpans = [];
  const tokens = [];
  const overlaps = (start, end) => protectedSpans.some(([a,b]) => start < b && end > a);
  for (const {pattern, reason} of protectedPatterns) {
    for (const match of source.matchAll(pattern)) {
      const start = match.index, end = start + match[0].length;
      if (overlaps(start, end)) continue;
      protectedSpans.push([start, end]);
      tokens.push({source:match[0],start,end,status:"CONTEXT_REQUIRED",reason,offset_unit:"utf16_code_unit"});
    }
  }
  const commaRun = new RegExp(cardinalLeft + String.raw`\p{Nd}+(?:,\p{Nd}+)+` + right, "gu");
  const validGrouping = /^\p{Nd}{1,3}(?:,\p{Nd}{3})+$/u;
  for (const match of source.matchAll(commaRun)) {
    const start=match.index,end=start+match[0].length;
    if (!validGrouping.test(match[0].split(".")[0]) && !overlaps(start,end)) {
      protectedSpans.push([start,end]);
      tokens.push({source:match[0],start,end,status:"INVALID",reason:"invalid thousands grouping",offset_unit:"utf16_code_unit"});
    }
  }
  const cardinal = new RegExp(cardinalLeft + String.raw`[+-]?(?:\p{Nd}{1,3}(?:,\p{Nd}{3})+|\p{Nd}+)(?:\.\p{Nd}+)?` + right, "gu");
  const replacements = [];
  for (const match of source.matchAll(cardinal)) {
    const start=match.index,end=start+match[0].length;
    if (overlaps(start,end)) continue;
    try {
      const spokenForm=spellout(match[0]);
      replacements.push({start,end,spokenForm});
      tokens.push({source:match[0],start,end,status:"EXPANDED",spoken_form:spokenForm,offset_unit:"utf16_code_unit"});
    } catch (error) {
      tokens.push({source:match[0],start,end,status:error?.code==="NUMERIC_CONTEXT_REQUIRED"?"CONTEXT_REQUIRED":"INVALID",reason:error?.message||"invalid numeric token",offset_unit:"utf16_code_unit"});
    }
  }
  replacements.sort((a,b)=>a.start-b.start);
  let output="",cursor=0;
  for (const item of replacements) {
    output+=source.slice(cursor,item.start)+item.spokenForm;
    cursor=item.end;
  }
  output+=source.slice(cursor);
  tokens.sort((a,b)=>a.start-b.start);
  return {text:output,tokens};
}

export function expandBurmeseNumericTokens(text) {
  return expandNumericTokens(text, spelloutBurmeseCardinal);
}
