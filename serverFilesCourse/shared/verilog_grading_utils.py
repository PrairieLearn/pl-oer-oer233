import re
import sys

def eprint(*args, **kwargs):
    print(*args, file=sys.stderr, **kwargs)

def remove_modules(content, modules_to_remove):
    """
    Remove specified modules from Verilog code.

    Args:
        content: The Verilog code content
        modules_to_remove: List of module names to remove (e.g., ['dffe'])

    Returns:
        The code with specified modules removed.
    """
    for module_name in modules_to_remove:
        # Match module declaration from 'module name' to 'endmodule'
        # This regex handles module with parameters and ports
        pattern = r'\bmodule\s+' + re.escape(module_name) + r'\b.*?endmodule\b'
        content = re.sub(pattern, '', content, flags=re.DOTALL | re.IGNORECASE)
    return content

def remove_comments(content):
    """
    Remove single-line (//) and multi-line (/* */) comments from Verilog code.
    Returns the code without comments.
    """
    # Remove multi-line comments /* ... */
    content = re.sub(r'/\*.*?\*/', '', content, flags=re.DOTALL)
    # Remove single-line comments //
    content = re.sub(r'//.*?$', '', content, flags=re.MULTILINE)
    return content

TB_SIMULATION_END_BLOCK_AM = """    // periodically check for the end of simulation.  When it happens
    // dump the register file contents.
    always @(negedge clock)
    begin
        if ((done === 1'b1) | (except === 1'b1))
        begin
            $display ( "Dumping register state: " );
            $display ( "  Register :  hex-value (  dec-value )" );
            for (i = 0 ; i < 32 ; i = i + 1)
                $display ( "%d: 0x%x ( %d )", i, am.rf.r[i], am.rf.r[i]);
            $display ( "Done.  Simulation ending." );
            $finish;
        end
    end"""

TB_SIMULATION_END_BLOCK_AM2 = """always @(negedge clock)
    begin
        if (done == 1'b1)
        begin
            $display ( "Dumping register state: " );
            $display ( "  Register :  hex-value (  dec-value )" );
            for (i = 0 ; i < 32 ; i = i + 1)
                $display ( "%d: 0x%x ( %d )", i, am.rf.r[i], am.rf.r[i]);
            $display ( "Done.  Simulation ending." );
            $finish;
        end
    end"""

TB_SIMULATION_END_BLOCK_FM = """    // periodically check for the end of simulation.  When it happens
    // dump the register file contents.
    always @(negedge clk)
    begin
        #0;
        if ((done === 1'b1) | (except === 1'b1))
        begin
            $display ( "Dumping register state: " );
            $display ( "  Register :  hex-value (  dec-value )" );
            for (i = 0 ; i < 32 ; i = i + 1)
                $display ( "%d: 0x%x ( %d )", i, fm.rf.r[i], fm.rf.r[i]);
            $display ( "Done.  Simulation ending." );
            $finish;
        end
    end"""

TB_SIMULATION_END_BLOCK_PM = """   always @(negedge clk)
     begin
        if (done === 1'b1)
        begin
           $display ( "Dumping register state: " );
           $display ( "  Register :  hex-value (  dec-value )" );
           for (i = 0 ; i < 32 ; i = i + 1)
              $display ( "%d: 0x%x ( %d )", i, pm.rf.r[i], pm.rf.r[i]);

           $display ( "\\nDumping memory state: " );
           $display ( "   Address :  hex-value (  dec-value )" );
           for (i = 16384 ; i < 16389 ; i = i + 1)
              $display ( " 0x%x: 0x%x ( %d )", 32'h10000000 + (i << 2), pm.data_memory.data_seg[i], pm.data_memory.data_seg[i]);

           $display ( "Done.  Simulation ending." );
           $finish;
        end
     end"""

TB_SIMULATION_END_BLOCK_M = """always @(negedge clk)
     begin
        if (done === 1'b1)
        begin
           $display ( "Dumping register state: " );
           $display ( "  Register :  hex-value (  dec-value )" );
           for (i = 0 ; i < 32 ; i = i + 1)
              $display ( "%d: 0x%x ( %d )", i, m.rf.r[i], $signed(m.rf.r[i]));

           $display ( "\\nDumping memory state: " );
           $display ( "   Address :  hex-value (  dec-value )" );
           for (i = 16384 ; i < 16389 ; i = i + 1)
              $display ( " 0x%x: 0x%x ( %d )", 32'h10000000 + (i << 2), m.data_memory.data_seg[i], $signed(m.data_memory.data_seg[i]));

           $display ( "Done.  Simulation ending." );
           $finish;
        end
     end"""

def remove_tb_simulation_end_block(content):
    """
    Remove the standard testbench simulation end block from content.
    """
    content = content.replace(TB_SIMULATION_END_BLOCK_AM, '')
    content = content.replace(TB_SIMULATION_END_BLOCK_AM2, '')
    content = content.replace(TB_SIMULATION_END_BLOCK_FM, '')
    content = content.replace(TB_SIMULATION_END_BLOCK_PM, '')
    content = content.replace(TB_SIMULATION_END_BLOCK_M, '')
    return content

def check_localparam(filename):
    """
    Check if the Verilog file contains localparam keyword.
    Ignores commented code.
    Returns True if localparam is found, False otherwise.
    """
    try:
        with open(filename, 'r') as f:
            content = f.read()
            # Remove comments first
            content = remove_comments(content)
            # Use regex to find localparam keyword (word boundary to avoid false matches)
            if re.search(r'\blocalparam\b', content):
                return True
    except Exception as e:
        eprint("Error reading file {0}: {1}".format(filename, e))
    return False

def check_named_port_mapping(filename):
    """
    Check if the Verilog file contains named port mapping (e.g., .port_name(...)).
    Ignores commented code.
    Returns True if named port mapping is found, False otherwise.
    """
    try:
        with open(filename, 'r') as f:
            content = f.read()
            # Remove comments first
            content = remove_comments(content)
            # Check for named port mapping: .port_name(
            # This matches: .q(...), .d(...), .clk(...), etc.
            if re.search(r'\.\w+\s*\(', content):
                return True
    except Exception as e:
        eprint("Error reading file {0}: {1}".format(filename, e))
    return False

def check_timescale(filename):
    """
    Check if the Verilog file contains `timescale directive.
    Case-insensitive check. Ignores commented code.
    Returns True if `timescale is found, False otherwise.
    """
    try:
        with open(filename, 'r') as f:
            content = f.read()
            # Remove comments first
            content = remove_comments(content)
            # Check for `timescale (case-insensitive)
            if re.search(r'`timescale', content, re.IGNORECASE):
                return True
    except Exception as e:
        eprint("Error reading file {0}: {1}".format(filename, e))
    return False

def check_include(filename):
    """
    Check if the Verilog file contains `include directive.
    Case-insensitive check. Ignores commented code.
    Returns True if `include is found, False otherwise.
    """
    try:
        with open(filename, 'r') as f:
            content = f.read()
            # Remove comments first
            content = remove_comments(content)
            # Check for `include (case-insensitive)
            if re.search(r'`include', content, re.IGNORECASE):
                return True
    except Exception as e:
        eprint("Error reading file {0}: {1}".format(filename, e))
    return False

def check_generate(filename):
    """
    Check if the Verilog file contains generate or genvar statements.
    Case-insensitive check. Ignores commented code.
    Returns True if generate or genvar statements are found, False otherwise.
    """
    try:
        with open(filename, 'r') as f:
            content = f.read()
            # Remove comments first
            content = remove_comments(content)
            # Check for generate or genvar keywords (with word boundaries to avoid false matches)
            if re.search(r'\b(generate|genvar)\b', content, re.IGNORECASE):
                return True
    except Exception as e:
        eprint("Error reading file {0}: {1}".format(filename, e))
    return False

def check_always(filename):
    """
    Check if the Verilog file contains disallowed always statements.
    These are disallowed:
    - always @* begin
    - always @(*)
    - always @(...) with any content in parentheses
    Case-insensitive check. Ignores commented code.
    Returns True if disallowed statements are found, False otherwise.
    """
    try:
        with open(filename, 'r') as f:
            content = f.read()
            # Remove comments first
            content = remove_comments(content)
            # Check for problematic always patterns:
            # 1. always @* begin
            if re.search(r'\balways\s+@\s*\*\s+begin\b', content, re.IGNORECASE):
                return True
            # 2. always @(*) or always @(anything in parentheses)
            # This matches: always @(*), always @(#...), always @(signal), etc.
            if re.search(r'\balways\s+@\s*\([^)]*\)', content, re.IGNORECASE):
                return True
    except Exception as e:
        eprint("Error reading file {0}: {1}".format(filename, e))
    return False

def check_conditional(filename):
    """
    Check if the Verilog file contains disallowed if, else if, or else statements.
    Case-insensitive check. Ignores commented code.
    Returns True if disallowed statements are found, False otherwise.
    """
    try:
        with open(filename, 'r') as f:
            content = f.read()
            # Remove comments first
            content = remove_comments(content)
            # Check for if, else if, or else keywords (with word boundaries)
            if re.search(r'\b(if|else\s+if|else)\b', content, re.IGNORECASE):
                return True
    except Exception as e:
        eprint("Error reading file {0}: {1}".format(filename, e))
    return False

def check_case(filename):
    """
    Check if the Verilog file contains case statements.
    Case-insensitive check. Ignores commented code.
    Returns True if case statements are found, False otherwise.
    """
    try:
        with open(filename, 'r') as f:
            content = f.read()
            # Remove comments first
            content = remove_comments(content)
            # Check for case keyword (with word boundary to avoid false matches)
            if re.search(r'\bcase\b', content, re.IGNORECASE):
                return True
    except Exception as e:
        eprint("Error reading file {0}: {1}".format(filename, e))
    return False

def check_content_localparam(content):
    """Check content for localparam keyword."""
    content = remove_comments(content)
    return bool(re.search(r'\blocalparam\b', content))

def check_content_named_port_mapping(content):
    """Check content for named port mapping."""
    content = remove_comments(content)
    return bool(re.search(r'\.\w+\s*\(', content))

def check_content_timescale(content):
    """Check content for `timescale directive."""
    content = remove_comments(content)
    return bool(re.search(r'`timescale', content, re.IGNORECASE))

def check_content_include(content):
    """Check content for `include directive."""
    content = remove_comments(content)
    return bool(re.search(r'`include', content, re.IGNORECASE))

def check_content_generate(content):
    """Check content for generate or genvar statements."""
    content = remove_comments(content)
    return bool(re.search(r'\b(generate|genvar)\b', content, re.IGNORECASE))

def check_content_always(content):
    """Check content for disallowed always statements."""
    content = remove_comments(content)
    if re.search(r'\balways\s+@\s*\*\s+begin\b', content, re.IGNORECASE):
        return True
    if re.search(r'\balways\s+@\s*\([^)]*\)', content, re.IGNORECASE):
        return True
    return False

def check_content_conditional(content):
    """Check content for disallowed if, else if, or else statements."""
    content = remove_comments(content)
    return bool(re.search(r'\b(if|else\s+if|else)\b', content, re.IGNORECASE))

def check_content_case(content):
    """Check content for case statements."""
    content = remove_comments(content)
    return bool(re.search(r'\bcase\b', content, re.IGNORECASE))

def check_verilog_submissions(graded_files, excluded_modules=None, remove_tb_end_block=True):
    """
    Check all Verilog files for disallowed constructs.

    Args:
        graded_files: List of Verilog filenames to check, or list of tuples
                      (filename, [modules_to_exclude]) for per-file exclusion
        excluded_modules: Optional dict mapping filename to list of module names to exclude
                          e.g., {'register.v': ['dffe']}
        remove_tb_end_block: If True, remove standard testbench simulation end block before checking

    Returns:
        A dictionary containing:
        - is_valid (bool): True if all checks pass, False if any violation found
        - error_message (str): Error message if violations found, None otherwise
        - violation flags (bool): localparam_violation, named_port_mapping_violation, etc.
    """
    if excluded_modules is None:
        excluded_modules = {}

    error_message_text = 'Your submitted code uses illegal operations that are not permitted in this course. \nPlease see the Allowed Verilog Operators for a list of allowed operations. \nYour use of illegal operations reflects the type of code typically generated by AI. \nUse of AI to write or correct your code is not allowed. \nIf this is your first time seeing this error, consider this a warning. \nReceiving this error multiple times could alert the course staff to investigate a possible academic integrity violation. \nIf you are confused about what features of you code led to this warning, please attend office hours or post a private message in the discussion board'

    # Initialize result with all flags set to False
    result = {
        'is_valid': True,
        'error_message': None,
        'localparam_violation': False,
        'named_port_mapping_violation': False,
        'timescale_violation': False,
        'include_violation': False,
        'generate_violation': False,
        'always_violation': False,
        'conditional_violation': False,
        'case_violation': False,
    }

    content_checks = [
        (check_content_localparam, 'localparam_violation'),
        (check_content_named_port_mapping, 'named_port_mapping_violation'),
        (check_content_timescale, 'timescale_violation'),
        (check_content_include, 'include_violation'),
        (check_content_generate, 'generate_violation'),
        (check_content_always, 'always_violation'),
        (check_content_conditional, 'conditional_violation'),
        (check_content_case, 'case_violation'),
    ]

    # Check all files and collect all violations
    for verilog_file in graded_files:
        try:
            with open(verilog_file, 'r') as f:
                content = f.read()

            # Remove standard testbench simulation end block if requested
            if remove_tb_end_block:
                content = remove_tb_simulation_end_block(content)

            # Remove excluded modules if specified for this file
            if verilog_file in excluded_modules:
                content = remove_modules(content, excluded_modules[verilog_file])

            for check_func, violation_flag in content_checks:
                if check_func(content):
                    result['is_valid'] = False
                    result[violation_flag] = True
                    result['error_message'] = error_message_text

        except Exception as e:
            eprint("Error reading file {0}: {1}".format(verilog_file, e))

    return result
