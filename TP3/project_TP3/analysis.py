import statistics
from students import students

average = []
age = []

for element in students: 
    average.append(element.average)
    age.append(element.age)

mean = statistics.mean(average)
median = statistics.median(average)
standard_deviation = statistics.stdev(average)
minimum = min(average)
maximum = max(average)
mean_age = statistics.mean(age)

with open("results/report.txt", "w") as file:
    file.write(f"Mean: {mean}\n")
    file.write(f"Median: {median}\n")
    file.write(f"Standard deviation: {standard_deviation}\n")
    file.write(f"Minimum: {minimum}\n")
    file.write(f"Maximum: {maximum}\n")
    file.write(f"Mean age: {mean_age}\n")
    