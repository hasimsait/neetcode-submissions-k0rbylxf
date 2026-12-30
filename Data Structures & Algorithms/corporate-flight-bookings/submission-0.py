class Solution:
    def corpFlightBookings(self, bookings: List[List[int]], n: int) -> List[int]:
        rd=[0]*(n+2)
        for s,e,seats in bookings:
            rd[s]+=seats
            rd[e+1]-=seats
        c=0
        for i,r in enumerate(rd):
            c+=r
            rd[i]=c
        return rd[1:-1]

