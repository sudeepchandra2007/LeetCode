class Solution(object):
    def resultingString(self, s):
        arr = list(s)
        top = 0

        for i in range(len(arr)):
            if top > 0 and (
                abs(ord(arr[top-1]) - ord(arr[i])) == 1
                or {arr[top-1], arr[i]} == {'a', 'z'}
            ):
                top -= 1
            else:
                arr[top] = arr[i]
                top += 1

        return ''.join(arr[:top])