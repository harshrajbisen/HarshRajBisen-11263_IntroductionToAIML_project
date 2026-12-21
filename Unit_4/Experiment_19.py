p_a = 0.1               # P(A)
not_p_a = 1 - p_a       # P(not A) = 0.9

p_b_given_a = 900/1000      # P(B | A) = 0.9
p_b_given_not_a = 45/900    # P(B | not A) = 0.05

# Bayes' Theorem: P(A | B) = P(B | A) * P(A) / [P(B | A)*P(A) + P(B | not A)*P(not A)]
numerator = p_b_given_a * p_a
denominator = (p_b_given_a * p_a) + (p_b_given_not_a * not_p_a)

p_a_given_b = numerator / denominator
print(p_b_given_a )
print(numerator)
print(denominator)
print(p_a_given_b)  # Output: 0.6666666666666667 (or 2/3)