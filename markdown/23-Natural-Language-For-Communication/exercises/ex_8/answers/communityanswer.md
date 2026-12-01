Grammatical examples are "two o'clock", "two", "2 p.m.", "two in the afternoon", "midnight", "noon", "12:46", "14:30", "twelve forty-six", "seven oh five", "half past two", "a quarter to three", "twenty past six", "ten minutes to eight", "twenty-three minutes past four". Ungrammatical ones are "thirteen o'clock" ("o'clock" only goes with the hours of a 12-hour clock), "half past two fifteen" (a time expressed relative to an hour cannot also carry minutes), "half to three" (English has "half past" but not "half to"), "twenty-three past four" (minutes that are not a multiple of five need the word "minutes"), "noon p.m.", "12:61" and "25:00".

The grammar below covers these cases; nonterminals start with a capital letter, terminals are in quotes, and alternatives are separated by `|`.

```
Time        → Clock | Clock DayPart | "noon" | "midday" | "midnight"
Clock       → Hour12 "o'clock" | Hour12 | Hour12 MinuteWord
            | HourDigits | Relative | Digital
DayPart     → "a.m." | "p.m." | "in the morning" | "in the afternoon"
            | "in the evening" | "at night"
Relative    → Fraction "past" Hour12 | Quarter "to" Hour12
            | Five "past" Hour12 | Five "to" Hour12
            | Minutes "minutes past" Hour12 | Minutes "minutes to" Hour12
            | "one minute past" Hour12 | "one minute to" Hour12
Fraction    → Quarter | "half"
Quarter     → "quarter" | "a quarter"
Five        → "five" | "ten" | "twenty" | "twenty-five"
Minutes     → Number2to29
MinuteWord  → "oh" Digit | Teen | Tens | Tens "-" Digit
Hour12      → "one" | "two" | ... | "twelve"
HourDigits  → "1" | "2" | ... | "12"
Digital     → Hour24 ":" Min60
Hour24      → "0" | "00" | "1" | "01" | ... | "23"
Min60       → D05 D09
D05         → "0" | "1" | "2" | "3" | "4" | "5"
D09         → "0" | "1" | ... | "9"
Digit       → "one" | ... | "nine"
Teen        → "ten" | "eleven" | ... | "nineteen"
Tens        → "twenty" | "thirty" | "forty" | "fifty"
Number2to29 → "two" | ... | "twenty-nine"
```

A few constraints are not captured by this context-free grammar, and would need features (or a larger grammar): a digital time with a 24-hour value greater than 12 should not take a day part ("14:30 p.m." is odd), "noon" and "midnight" take none, and "twelve in the morning" is unusual. The semantics follows the structure: "a quarter to three" denotes $3{:}00 - 0{:}15 = 2{:}45$, and "seven oh five" denotes 7:05, each rule of `Relative` adding or subtracting its minutes from the hour, and a day part of "p.m." adding 12 hours to an hour from 1 to 11.
