class Flight:
    def __init__(self,flight_no,source,destination,base_fare):
        self.flight_no = flight_no
        self.source=source
        self.destination = destination
        self.base_fare = base_fare
        
    def get_flight_info(self):
        return self.flight_no,self.source,self.destination

    def calculate_fare(self,passenger_count = "", discount_percent = ""):
        if discount_percent == "":
            total_fare = self.base_fare * passenger_count
            print("total_fare without discount:",total_fare)
        else:
            total_fare = self.base_fare * passenger_count
            total_discount = total_fare - (total_fare * discount_percent/100)
            print("total_fare with discount:",total_discount)
            

    def update_route(self,source = "",des = ""):
        if source == "":
            print("Source:", source)
        else:
            print("Source & destination:", source + des)

        
fg = Flight("F-100","CHENNAI","BANGALORE",4000)
y = fg.get_flight_info()
print("get_flight_info details:",y)
fg.calculate_fare(2)
fg.calculate_fare(2,5)
fg.update_route("BANGALORE")
fg.update_route("CHENNAI,BANGALORE")
