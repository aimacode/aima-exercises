The program follows the protocol of Exercise 16.11: it fixes the utilities of a worst and a best amount, $U(0)=0$ and $U(M_{\max})=1$, and for each intermediate amount $M$ looks for the probability $p$ at which the subject is indifferent between $M$ for sure and the lottery $[p, M_{\max}; 1-p, 0]$. Thus, $U(M)=p$. Each search is a bisection on $p$, which needs about 7 questions for a precision of 0.01. Each point is asked twice, once with the lottery shown first and once with the sure amount shown first, and the program reports the difference, since it measures the consistency of the subject on the same question.

```python
def ask(m, p, m_max, sure_first):
    """Return True if the subject prefers the sure amount m to [p, m_max; 1-p, 0]."""
    sure, lot = f'${m:,} for sure', f'a {p:.0%} chance of ${m_max:,} (else nothing)'
    first, second = (sure, lot) if sure_first else (lot, sure)
    ans = input(f'Do you prefer (1) {first} or (2) {second}? ').strip()
    return (ans == '1') == sure_first

def assess(m, m_max, sure_first, eps=0.01):
    lo, hi = 0.0, 1.0                    # U(m) lies in [lo, hi]
    while hi - lo > eps:
        p = (lo + hi) / 2
        if ask(m, p, m_max, sure_first):
            lo = p                       # the sure amount is worth more than p
        else:
            hi = p
    return (lo + hi) / 2

def utility_curve(amounts, m_max):
    curve = {0: 0.0, m_max: 1.0}
    for m in amounts:
        u1, u2 = assess(m, m_max, True), assess(m, m_max, False)
        curve[m] = (u1 + u2) / 2
        print(f'U({m:,}) = {curve[m]:.2f} (two assessments differ by {abs(u1 - u2):.2f})')
    return dict(sorted(curve.items()))

# e.g., utility_curve([100, 1000, 5000, 10000, 50000], 100000)
```

A further consistency check, which the program can add with a few lines, is to assess the same amount against a different upper prize (e.g., $U(1000)$ with $M_{\max}=10{,}000$ and then $U(10{,}000)$ with $M_{\max}=100{,}000$) and compare the product of the two answers with the direct assessment of $U(1000)$ with $M_{\max}=100{,}000$, which utility theory requires to be equal.

The program has not been run on actual subjects for this answer, and hence what follows is only what one can expect from such sessions, not a measurement. For one individual, the two orders of presentation give values that differ by a few hundredths, and sometimes by 0.1 or more for the large amounts; the chained assessments of the previous paragraph are rarely consistent. An answer often moves toward the first value of $p$ that is proposed, which is an anchoring effect of the bisection procedure (starting it from a random $p$ reduces it). Across individuals one expects curves that are concave for gains, i.e., risk averse, with a curvature that decreases with net worth when the amounts are measured in absolute dollars, and that are more alike when the amounts are expressed as fractions of the wealth of the subject, as the logarithmic utility of section 16.3 predicts. Whether political outlook has any effect of its own cannot be told from a few subjects, since it is confounded with wealth and with how each subject reads the questions.
