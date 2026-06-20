### syscall constants
PRINT_STRING            = 4

### MMIO addrs
ANGLE                   = 0xffff0014
ANGLE_CONTROL           = 0xffff0018
VELOCITY                = 0xffff0010

TIMER                   = 0xffff001c

BONK_INT_MASK           = 0x1000      ## Bonk
BONK_ACK                = 0xffff0060  ## Bonk
TIMER_INT_MASK          = 0x8000      ## Timer
TIMER_ACK               = 0xffff006c  ## Timer

.data  # Space for global variables that users and kernel can access
##
has_bonked: .byte 0                 # bonk flag
has_timer:  .byte 0                 # timer flag

.text 
main:                               # ENABLE INTERRUPTS
  li     $t4, TIMER_INT_MASK        # timer interrupt enable bit
  or     $t4, $t4, BONK_INT_MASK    # bonk interrupt bit
  or     $t4, $t4, 1                # global interrupt enable
  mtc0   $t4, $12                   # set interrupt mask (Status register)

                                    # REQUEST TIMER INTERRUPT
  lw     $v0, TIMER                 # read current time
  add    $v0, $v0, 50               # add 50 to current time
  sw     $v0, TIMER                 # request timer interrupt in 50 cycles

  li     $a0, 10                    # set spimbot velocity to 10
  sw     $a0, VELOCITY($zero)       # drive

infinite: 

 
  # Respond to a bonk
  la      $t5, has_bonked          # get location of flag for bonks
  lb      $t6, 0($t5)              # check current value of bonk
  beq     $t6, $zero, no_bonk      # check if bonk flag is 0 or 1
  li      $a0, 180                 # ???
  sw      $a0, ANGLE($zero)        # ???
  li      $a1, 0                   # ???
  sw      $a1, ANGLE_CONTROL($zero)# ???

  sb      $zero, 0($t5)            # reset bonk flag
no_bonk:

  # Respond to a timer
  la      $t5, has_timer              # get location of flag for timer
  lb      $t6, 0($t5)                 # check current value of timer
  beq     $t6, $zero, no_timer        # check if timer flag is 0 or 1
  li      $a0, 90                     # ???
  sw      $a0, ANGLE($zero)           # ???
  sw      $zero, ANGLE_CONTROL($zero) # ???

  lw      $a1, TIMER                  # current time
  add     $a1, $a1, 50000  
  sw      $a1, TIMER                  # request timer in 50000

  sb      $zero, 0($t5)               # reset timer flag
no_timer:

 j infinite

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
