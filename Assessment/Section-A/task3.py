""" You decide to model this using a DeliveryPartner base class and a SeniorPartner
subclass. Justify why inheritance is the right design here rather than adding an optional
performance_score field to a single class. What problem does method overriding solve when
SeniorPartner's assign_order() must log the score to a file while DeliveryPartner's version does
not?"""

class DeliveryPartner:
    def __init__(self,name,phoneno):
        self.name=name
        self.phoneno=phoneno
        self.assign_orders=[]

    def assign_order(self,order):
        self.assign_orders.append(order)
    