def three_number_sum(array, target):
    array.sort()
    triplets = []
    
    for i in range(len(array) - 2):
        left = i + 1
        right = len(array) - 1
        
        while left < right:
            current_sum = array[i] + array[left] + array[right]
            
            if current_sum == target:
                triplets.append([array[i], array[left], array[right]])
                # BUG: The pointers 'left' and 'right' are not updated after a match.
                # This results in an infinite loop when a valid triplet is found.
            elif current_sum < target:
                left += 1
            elif current_sum > target:
                right -= 1
                
    return triplets

# Example usage:
# print(three_number_sum([12, 3, 1, 2, -6, 5, -8, 6], 0))
