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
  if (fraction !== undefined) result += "ဒသမ" + [...fraction].map((digit) => ONES[Number(digit)]).join("");
  return (negative ? "အနုတ်" : "") + result;
}
