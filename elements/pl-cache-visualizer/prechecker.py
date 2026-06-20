import sys
from tinycc import TinyCC
from ctypes import c_int, CFUNCTYPE

code = sys.stdin.read()
# compile code
state = TinyCC().create_state()
state.add_option('-w')
state.compile(code)
state.relocate()
# run code
main = state.get_symbol("main_safe", CFUNCTYPE(c_int)) 
main()