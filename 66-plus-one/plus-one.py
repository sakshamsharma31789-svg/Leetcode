class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        result = 0
        for num in digits:
            result = result*10+num
        result +=1
        arr = [int(digits) for digits in str(result)]
        return arr