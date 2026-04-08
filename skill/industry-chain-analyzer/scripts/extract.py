import re
import sys

def check_mermaid_syntax(markdown_file):
    """
    检查 Markdown 文件中是否包含有效的 Mermaid 语法图表，并进行简单的语法检查。
    """
    try:
        with open(markdown_file, 'r', encoding='utf-8') as f:
            content = f.read()
            
        mermaid_blocks = re.findall(r'```mermaid\n(.*?)\n```', content, re.DOTALL)
        
        if not mermaid_blocks:
            print("Warning: 未在文件中找到 Mermaid 图表代码块。请确保使用了 ```mermaid 语法。")
            return False

        for block in mermaid_blocks:
            lines = block.strip().split('\n')
            if not lines[0].startswith('graph TD') and not lines[0].startswith('graph LR'):
                print("Warning: Mermaid 图表可能未以 'graph TD' 或 'graph LR' 开头，请检查图表方向声明。")
                return False
                
            print("Info: 发现有效的 Mermaid 代码块，初步检查通过。")
            # 这里可以添加更复杂的正则表达式来验证节点和连线的语法
            
        return True

    except FileNotFoundError:
        print(f"Error: 找不到文件 {markdown_file}")
        return False

def check_structure(markdown_file):
    """
    检查生成的报告是否包含必须的模板章节。
    """
    try:
         with open(markdown_file, 'r', encoding='utf-8') as f:
            content = f.read()
            
         required_sections = ["核心观点摘要", "产业链拓扑图谱", "各环节深度拆解", "上游", "中游", "下游"]
         missing_sections = []
         for section in required_sections:
             if section not in content:
                 missing_sections.append(section)
                 
         if missing_sections:
             print(f"Warning: 报告可能缺少以下核心章节: {', '.join(missing_sections)}")
             return False
             
         print("Info: 报告结构完整，包含所有必填章节。")
         return True
         
    except FileNotFoundError:
        print(f"Error: 找不到文件 {markdown_file}")
        return False


if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_file = sys.argv[1]
        print(f"开始检查文件: {target_file}...\n")
        syntax_ok = check_mermaid_syntax(target_file)
        structure_ok = check_structure(target_file)
        
        if syntax_ok and structure_ok:
            print("\n✅ 检查通过：报告格式及图谱语法符合规范。")
            sys.exit(0)
        else:
            print("\n❌ 检查失败：报告存在格式或语法问题，请查看上方警告信息。")
            sys.exit(1)
    else:
        print("Usage: python extract.py <path_to_markdown_report>")