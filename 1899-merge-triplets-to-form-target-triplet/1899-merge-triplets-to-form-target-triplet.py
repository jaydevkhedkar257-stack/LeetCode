class Solution:
    def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:
        isa, isb, isc = False, False, False
        a, b, c = [], [], []
        for i in range(len(triplets)):
            if triplets[i][0] == target[0] and triplets[i][1] <= target[1] and triplets[i][2] <= target[2]:
                a.append(i)
                isa = True
            if triplets[i][1] == target[1] and triplets[i][2] <= target[2] and triplets[i][0] <= target[0]:
                b.append(i)
                isb = True
            if triplets[i][2] == target[2] and triplets[i][0] <= target[0] and triplets[i][1] <= target[1]:
                c.append(i)
                isc = True
        
        if not (isa and isb and isc):
            return False

        return True if a and b and c else False # The construction of target is garanteed if a, b, and c are non empty
        
        # for i in a:
        #     for j in b:
        #         for k in c:
        #             cand_a = max(triplets[i][0], triplets[j][0], triplets[k][0]) 
        #             cand_b = max(triplets[i][1], triplets[j][1], triplets[k][1]) 
        #             cand_c = max(triplets[i][2], triplets[j][2], triplets[k][2])
        #             if (cand_a == target[0]) and (cand_b == target[1]) and (cand_c == target[2]):
        #                 return True
        
            