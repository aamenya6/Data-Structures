# Algorithm for Sum of Distinct Elements

## Description

This algorithm calculates the sum of all distinct elements from two input arrays. It removes any duplicates before calculating the sum, ensuring that each unique number is only counted once.

## Algorithm Overview

- Initialize a sum variable to 0
- Create an empty array C to store unique elements
- Add all unique elements from array A to array C
- Add all unique elements from array B to array C (if not already present)
- Calculate the sum of all elements in array C
- Return the final sum

## Pseudocode

Algorithm: SumDistinctElements
Input: Two arrays A and B of integers
Output: Sum of all distinct elements from A and B

Begin
Set sum ← 0
Create empty array C

    // Step 1: Add all unique elements from A
    For i ← 0 to length(A) - 1 do
        If A[i] not in C then
            Append A[i] to C
        EndIf
    EndFor

    // Step 2: Add unique elements from B
    For j ← 0 to length(B) - 1 do
        If B[j] not in C then
            Append B[j] to C
        EndIf
    EndFor

    // Step 3: Compute the total sum
    For k ← 0 to length(C) - 1 do
        Set sum ← sum + C[k]
    EndFor

    Return sum

End

## Example

Input:

- Array A = [3, 1, 7, 9, 7, 3]
- Array B = [2, 4, 1, 9, 3]

Output:

- Distinct elements = {1, 2, 3, 4, 7, 9}
- Sum = 26

Copyright <2025> <ABEL NYARUNDA>

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
