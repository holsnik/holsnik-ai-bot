import re
import sys

with open('bot (1).py', 'r', encoding='utf-8') as f:
    content = f.read()

lines = content.split('\n')
new_lines = []
i = 0
while i < len(lines):
    line = lines[i]
    if 'message.answer(' in line and not line.strip().startswith('#'):
        new_lines.append(line)
        i += 1
        block_lines = []
        depth = line.count('(') - line.count(')')
        while i < len(lines) and depth > 0:
            block_lines.append(lines[i])
            depth += lines[i].count('(') - lines[i].count(')')
            i += 1
        
        # Fix multi-line string literals in the block
        fixed_block = []
        j = 0
        while j < len(block_lines):
            bl = block_lines[j]
            stripped = bl.strip()
            
            # Check if line starts a string literal
            is_fstring = stripped.startswith('f"') or stripped.startswith("f'")
            is_plain_string = stripped.startswith('"') or stripped.startswith("'")
            
            if (is_fstring or is_plain_string) and not (stripped.endswith('"') or stripped.endswith('",') or stripped.endswith("'") or stripped.endswith("',")):
                # Multi-line string - find where it ends
                quote_char = '"' if '"' in stripped else "'"
                k = j + 1
                while k < len(block_lines):
                    if quote_char in block_lines[k]:
                        break
                    k += 1
                if k > j + 1:
                    # Convert to triple-quoted
                    prefix = 'f' if is_fstring else ''
                    first = block_lines[j]
                    indent = first[:len(first) - len(first.lstrip())]
                    first_fixed = first.replace(f'{prefix}"', f'{prefix}"""', 1) if quote_char == '"' else first.replace(f"{prefix}'", f"{prefix}'''", 1)
                    fixed_block.append(first_fixed)
                    j += 1
                    while j < k:
                        fixed_block.append(block_lines[j])
                        j += 1
                    last = block_lines[j]
                    last_fixed = last.replace('"', '"""', 1) if quote_char == '"' else last.replace("'", "'''", 1)
                    fixed_block.append(last_fixed)
                    j += 1
                else:
                    fixed_block.append(bl)
                    j += 1
            else:
                fixed_block.append(bl)
                j += 1
        
        new_lines.extend(fixed_block)
    else:
        new_lines.append(line)
        i += 1

result = '\n'.join(new_lines)
with open('bot_fixed.py', 'w', encoding='utf-8') as f:
    f.write(result)
print(f'Written bot_fixed.py ({len(result)} bytes)')
