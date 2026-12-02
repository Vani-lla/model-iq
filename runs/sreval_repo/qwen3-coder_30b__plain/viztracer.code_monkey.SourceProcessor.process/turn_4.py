def process(self, source: Any):
    if not isinstance(source, (str, bytes)):
        return source
    
    if isinstance(source, bytes):
        source = source.decode("utf-8")
    
    lines = source.splitlines(keepends=True)
    processed_lines = []
    
    for line in lines:
        original_line = line
        matched = False
        
        # Check for viztracer comment patterns
        # Look for lines starting with #!viztracer: 
        if line.strip().startswith("#!viztracer:"):
            # Extract the transformation part
            comment_content = line.strip()[12:].strip()  # Remove "#!viztracer:"
            
            # Apply transformation based on content
            if comment_content.startswith('log_instant("'):
                # This would be handled by the AstTransformer later
                # For now, we just keep it as is or remove it
                processed_lines.append(line)
                matched = True
            elif comment_content.startswith('log_var('):
                # This would be handled by the AstTransformer later
                processed_lines.append(line)
                matched = True
            elif comment_content.startswith('log_func_exec('):
                # This would be handled by the AstTransformer later
                processed_lines.append(line)
                matched = True
            elif comment_content.startswith('log_attr('):
                # This would be handled by the AstTransformer later
                processed_lines.append(line)
                matched = True
            elif comment_content.startswith('log_exception'):
                # This would be handled by the AstTransformer later
                processed_lines.append(line)
                matched = True
            elif comment_content.startswith('log_func_entry('):
                # This would be handled by the AstTransformer later
                processed_lines.append(line)
                matched = True
            else:
                # Unknown pattern, keep original line
                processed_lines.append(line)
                matched = True
        
        if not matched:
            processed_lines.append(line)
    
    return "".join(processed_lines)
