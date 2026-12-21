'''
Experiment 20: Write a Python program (using probability tables or a library such as pgmpy) to implement a simple Bayesian Network (e.g., the Burglary-Alarm problem) and compute joint and posterior probabilities.
'''
c1 = 0.90
c2 = 0.80
alarm = 0.01
no_bul = 0.998 #burglary
no_earthquake = 0.999


result = c1 * c2 * alarm * no_bul * no_earthquake

# Display result
print("Joint Probability =", result)
print("Percentage =", result * 100,"%")