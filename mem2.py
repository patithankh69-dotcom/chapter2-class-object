class Member:
    def __init__(self, member_id, name, visits_per_month, montths_since_join):
        self.member_id = member_id
        self.name = name
        self.visits_per_month = visits_per_month
        self.montths_since_join = montths_since_join
    def is_at_risk(self):
        return self.visits_per_month < 4 and self.montths_since_join > 6
    
    def summary(self):
        status = "เสี่ยง" if self.is_at_risk() else "ปกติ"
        return f"{self.name}({self.member_id}) - {status}"
m1 = Member("M001", "patithan khanbualom", 2, 10)
m2 = Member("M002", "john doe", 5, 12)
m3 = Member("M003", "jane smith", 1, 8)
m4 = Member("M004", "alice johnson", 3, 7)
print(m1.summary())
print(m2.summary())
print(m3.summary())
print(m4.summary())    