""" You decide to model this using a DeliveryPartner base class and a SeniorPartner
subclass. Justify why inheritance is the right design here rather than adding an optional
performance_score field to a single class. What problem does method overriding solve when
SeniorPartner's assign_order() must log the score to a file while DeliveryPartner's version does
not?"""

#using inheritance

class DeliveryPartner:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.active_orders = []

    def assign_order(self, order):
        self.active_orders.append(order)
        print("Order assigned:", order)


class SeniorPartner(DeliveryPartner):
    def __init__(self, name, phone, performance_score):
        super().__init__(name, phone)
        self.performance_score = performance_score

    def assign_order(self, order):
        self.active_orders.append(order)

        with open("senior_log.txt", "a") as file:
            file.write(
                f"Order: {order}, Score: {self.performance_score}\n"
            )

        print("Order assigned to senior partner:", order)

        
    