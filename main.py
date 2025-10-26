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
