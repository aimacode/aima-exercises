The agent has two parts: a parser for the description language, which returns the category and a list of modifiers $(attribute, op, value)$ (with $op$ and $value$ absent when the modifier only requires the attribute to exist), and a matcher that keeps the offers of the category that satisfy all the modifiers. Values may carry a unit (GHz, GB) or a currency sign, which the parser strips.

```python
import re

TOKEN = re.compile(r'\s*(with|and|,|=|>|<|\$?[\d.]+\s*(?:GHz|GB)?|[A-Za-z]+)')

def parse_description(text):
    """Description -> Category [Connector Modifier]*, Modifier -> Attribute [Op Value]."""
    tokens = [t.strip() for t in TOKEN.findall(text) if t.strip()]
    category, rest, modifiers = tokens[0], tokens[1:], []
    while rest:
        connector, attribute, rest = rest[0], rest[1], rest[2:]
        if connector not in ('with', 'and', ','):
            raise SyntaxError('expected a connector, found ' + connector)
        if rest and rest[0] in ('=', '>', '<'):
            value = float(re.sub(r'[^\d.]', '', rest[1]))
            modifiers.append((attribute, rest[0], value))
            rest = rest[2:]
        else:
            modifiers.append((attribute, None, None))
    return category, modifiers

def matches(product, modifiers):
    ops = {'=': lambda a, b: a == b, '>': lambda a, b: a > b, '<': lambda a, b: a < b}
    return all(attribute in product and (op is None or ops[op](product[attribute], value))
               for attribute, op, value in modifiers)

def shopping_agent(text, offers):
    """offers: a dict from categories to lists of products (dicts of attribute values)."""
    category, modifiers = parse_description(text)
    return [p for p in offers.get(category, []) if matches(p, modifiers)]
```

For instance, `parse_description('computer with CPU > 2.5 GHz and price < $500')` returns the category `'computer'` and the modifiers `[('CPU', '>', 2.5), ('price', '<', 500.0)]`; among three computers with (CPU, price) equal to (3.0 GHz, \$450), (2.0 GHz, \$300) and (3.2 GHz, \$700), the agent returns only the first, since the second has a slow CPU and the third is too expensive. A real agent would get the offers from the pages of the stores (as in the shopping agent of the chapter), normalize the units (MHz against GHz, prices in different currencies) and, when no offer satisfies all the modifiers, could relax the constraints and rank the offers by how much they violate them.
