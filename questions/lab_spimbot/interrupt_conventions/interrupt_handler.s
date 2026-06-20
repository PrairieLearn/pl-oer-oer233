.kdata                # interrupt handler data (separated just for readability)
                      # space for global variables that only the kernel can access
chunkIH:.space 8      # space for two registers
                      # we will use this space as a pseudo-stack
non_intrpt_str:   .asciiz "Non-interrupt exception\n"
unhandled_str:    .asciiz "Unhandled interrupt type\n"

.ktext 0x80000180
interrupt_handler:
.set noat  
  move    $k1, $at                 # Save $at                               
.set at
  la      $k0, chunkIH             # Set $k0 to point to chunkIH in kernel data segment
                                   # we will treat $k0 as a pseudo-stack-pointer
  sw      $a0, 0($k0)              # Get some free registers                  
  sw      $a1, 4($k0)              # by storing them to a global variable     

  mfc0    $k0, $13                 # Get Cause register                       
  srl     $a0, $k0, 2              # Shift so ExcCode is least-significant bits
  and     $a0, $a0, 0x1f           # Mask to reveal ExcCode field                            
  bne     $a0, 0, non_intrpt       # Branch on whether there is an exception

interrupt_dispatch:                # Interrupt:                             
  mfc0    $k0, $13                 # Get Cause register, again                 
  beq     $k0, $zero, done         # handled all outstanding interrupts     

  and     $a0, $k0, BONK_INT_MASK  # is there a bonk interrupt?                
  bne     $a0, 0, bonk_interrupt   

  and     $a0, $k0, TIMER_INT_MASK # is there a timer interrupt?
  bne     $a0, 0, timer_interrupt

  # add dispatch for other interrupt types here.
  li      $v0, PRINT_STRING        # Unhandled interrupt types
  la      $a0, unhandled_str
  syscall 
  j       done

bonk_interrupt:                    # spimbot bonked into a wall
  sw      $a1, BONK_ACK            # acknowledge interrupt

  la      $t0, has_bonked          # get address of bonk flag
  li      $t1, 1                   # prep 1 to change bonk flag
  sb      $t1, 0($t0)              # write 1 to tell user about bonk

  j       interrupt_dispatch       # see if other interrupts are waiting

timer_interrupt:                   # spimbot's timer alarm went off
  sw      $a1, TIMER_ACK           # acknowledge interrupt

  la      $t0, has_timer           # get address of timer flag
  li      $t1, 1                   # prep 1 to change timer flag
  sb      $t1, 0($t0)              # write 1 to tell user about timer

  j       interrupt_dispatch       # see if other interrupts are waiting

non_intrpt:                        # an exception occurred (Oh No!)
  li      $v0, PRINT_STRING
  la      $a0, non_intrpt_str
  syscall                          # print out an error message
  j       done

done:
  la      $k0, chunkIH
  lw      $a0, 0($k0)              # Restore saved registers
  lw      $a1, 4($k0)
.set noat
  move    $at, $k1                 # Restore $at
.set at 
  eret                             # Return from exception handler
