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
