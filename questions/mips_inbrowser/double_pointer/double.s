# Example solution is helpful for debugging your question
.globl  increment
# For sum
double: 
    li $v0,0                #sum=0 
    li $t0,0                #i=0
loop:          
    bge $t0, $a1, endloop
    mul $t1, $t0, 4         # t1 = 4*i
    add $t1, $a0, $t1       # t1 = &(A[i])
    lw  $t1, 0($t1)          # t1 = A[i]
    lw  $t1, 0($t1)          # t1 = *(A[i])
    add $v0, $v0, $t1       # sum = sum + t1
    add $t0, $t0, 1
    j    loop
endloop:
   jr  $ra


# For average
double:
    bne $a1, $0, begin
    li  $v0, 0
    j   end
begin:
    li $v0,0                #sum=0 
    li $t0,0                #i=0
loop:          
    bge $t0, $a1, endloop
    mul $t1, $t0, 4         # t1 = 4*i
    add $t1, $a0, $t1       # t1 = &(A[i])
    lw  $t1, 0($t1)          # t1 = A[i]
    lw  $t1, 0($t1)          # t1 = *(A[i])
    add $v0, $v0, $t1       # sum = sum + t1
    add $t0, $t0, 1
    j    loop
endloop:
    div $v0, $v0, $a1
end:
   jr  $ra

# For largest
double:
    bne $a1, $0, begin
    li  $v0, -1
    j   endloop
begin:
    lw  $t1, 0($a0)
    lw  $t1, 0($t1)
    add $v0, $t1, $0
    li  $t0, 0                #i=0
loop:          
    bge $t0, $a1, endloop
    mul $t1, $t0, 4         # t1 = 4*i
    add $t1, $a0, $t1       # t1 = &(A[i])
    lw  $t1, 0($t1)          # t1 = A[i]
    lw  $t1, 0($t1)          # t1 = *(A[i])
    ble $t1, $v0, next
    add $v0, $t1, $0
next:
    add $t0, $t0, 1
    j    loop
endloop:
   jr  $ra


# For smallest
double:
    bne $a1, $0, begin
    li  $v0, -1
    j   endloop
begin:
    lw  $t1, 0($a0)
    lw  $t1, 0($t1)
    add $v0, $t1, $0
    li  $t0, 0                #i=0
loop:          
    bge $t0, $a1, endloop
    mul $t1, $t0, 4         # t1 = 4*i
    add $t1, $a0, $t1       # t1 = &(A[i])
    lw  $t1, 0($t1)          # t1 = A[i]
    lw  $t1, 0($t1)          # t1 = *(A[i])
    bge $t1, $v0, next
    add $v0, $t1, $0
next:
    add $t0, $t0, 1
    j    loop
endloop:
   jr  $ra