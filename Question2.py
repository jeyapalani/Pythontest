#a
flight_no = "AI203"
base_fare = "4500.75"
tax_percent = "5"
seat_numbers = "12A,12B,14C,15D"
is_internation = "True"

final_fare = float(base_fare) + (float(base_fare) * int(tax_percent) /100)
print("a)final_fare:",final_fare)

#b
format = list(seat_numbers.split(","))
print("b)format:",format)

#c
setformat = set(format)
print("b)setformat:",setformat)

#d
international = bool(is_internation)
print("c)is_international:",international)

#e
flight_summary = [{ flight_no, int(final_fare),tuple(format)}]
print(flight_summary)
