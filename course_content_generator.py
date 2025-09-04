import streamlit as st
import json
from datetime import datetime
import re

# Tool functions
def file_read(filename):
    try:
        with open(filename, 'r') as f:
            return f.read()
    except FileNotFoundError:
        return "File not found"

def file_write(filename, content):
    with open(filename, 'w') as f:
        f.write(content)
    return f"Content saved to {filename}"

def calculator(expression):
    try:
        return str(eval(expression))
    except:
        return "Invalid expression"

def current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def generate_learning_objectives(topic, level, duration):
    objectives = {
        "beginner": [
            f"Define key concepts and terminology related to {topic}",
            f"Identify basic principles of {topic}",
            f"Demonstrate understanding through simple examples",
            f"Apply fundamental concepts to basic scenarios"
        ],
        "intermediate": [
            f"Analyze complex scenarios involving {topic}",
            f"Compare and contrast different approaches in {topic}",
            f"Synthesize information to solve intermediate problems",
            f"Evaluate the effectiveness of different {topic} strategies"
        ],
        "advanced": [
            f"Create innovative solutions using {topic} principles",
            f"Critically evaluate advanced {topic} methodologies",
            f"Design comprehensive {topic} frameworks",
            f"Lead discussions and mentor others in {topic}"
        ]
    }
    
    base_objectives = objectives.get(level.lower(), objectives["beginner"])
    return base_objectives[:int(duration.split()[0]) if duration.split()[0].isdigit() else 4]

def create_assessments(topic, question_count, assessment_type):
    assessments = []
    
    if assessment_type.lower() == "multiple choice":
        for i in range(int(question_count)):
            assessments.append({
                "question": f"Which of the following best describes {topic} concept {i+1}?",
                "options": ["Option A", "Option B", "Option C", "Option D"],
                "correct": "A",
                "explanation": f"Explanation for {topic} question {i+1}"
            })
    
    elif assessment_type.lower() == "true/false":
        for i in range(int(question_count)):
            assessments.append({
                "question": f"{topic} statement {i+1} is always true.",
                "answer": "False",
                "explanation": f"Explanation for {topic} true/false {i+1}"
            })
    
    elif assessment_type.lower() == "short answer":
        for i in range(int(question_count)):
            assessments.append({
                "question": f"Explain the key principles of {topic} concept {i+1}.",
                "sample_answer": f"Sample answer covering {topic} principles",
                "rubric": "Clear explanation (3pts), Examples (2pts), Accuracy (5pts)"
            })
    
    return assessments

def check_accessibility(content):
    issues = []
    
    # Check for alt text mentions
    if "image" in content.lower() and "alt" not in content.lower():
        issues.append("Images should include alt text descriptions")
    
    # Check for color-only instructions
    if re.search(r'\b(red|green|blue|yellow)\b', content.lower()):
        issues.append("Avoid using color as the only way to convey information")
    
    # Check for complex language
    sentences = content.split('.')
    long_sentences = [s for s in sentences if len(s.split()) > 20]
    if long_sentences:
        issues.append("Consider breaking down complex sentences for better readability")
    
    # Check for headings structure
    if content.count('#') == 0:
        issues.append("Add clear headings to structure content")
    
    return issues if issues else ["Content appears accessible"]

# Streamlit App
def main():
    st.set_page_config(page_title="Course Content Generator", page_icon="🎓")
    
    st.title("🎓 Course Content Generator")
    st.write("AI-powered tool for creating comprehensive educational content")
    
    # Sidebar for tools
    st.sidebar.title("Available Tools")
    st.sidebar.write("- Learning Objectives Generator")
    st.sidebar.write("- Assessment Creator")
    st.sidebar.write("- Interactive Exercise Designer")
    st.sidebar.write("- Accessibility Checker")
    st.sidebar.write("- File Operations")
    st.sidebar.write("- Calculator")
    
    # Chat interface
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask me to create course content..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        with st.chat_message("user"):
            st.markdown(prompt)
        
        with st.chat_message("assistant"):
            response = process_request(prompt)
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})

def process_request(prompt):
    prompt_lower = prompt.lower()
    
    # Learning objectives generation
    if "learning objective" in prompt_lower or "lesson" in prompt_lower:
        topic = extract_topic(prompt)
        level = extract_level(prompt)
        duration = extract_duration(prompt)
        
        objectives = generate_learning_objectives(topic, level, duration)
        
        response = f"## Learning Objectives for {topic.title()}\n\n"
        for i, obj in enumerate(objectives, 1):
            response += f"{i}. {obj}\n"
        
        response += f"\n**Level:** {level.title()}\n**Duration:** {duration}\n**Generated:** {current_time()}"
        return response
    
    # Assessment generation
    elif "quiz" in prompt_lower or "assessment" in prompt_lower or "question" in prompt_lower:
        topic = extract_topic(prompt)
        count = extract_number(prompt)
        assessment_type = extract_assessment_type(prompt)
        
        assessments = create_assessments(topic, count, assessment_type)
        
        response = f"## {assessment_type.title()} Assessment: {topic.title()}\n\n"
        for i, assessment in enumerate(assessments, 1):
            response += f"**Question {i}:** {assessment['question']}\n"
            if 'options' in assessment:
                for opt in assessment['options']:
                    response += f"- {opt}\n"
                response += f"**Correct Answer:** {assessment['correct']}\n"
            elif 'answer' in assessment:
                response += f"**Answer:** {assessment['answer']}\n"
            elif 'sample_answer' in assessment:
                response += f"**Sample Answer:** {assessment['sample_answer']}\n"
                response += f"**Rubric:** {assessment['rubric']}\n"
            response += f"**Explanation:** {assessment['explanation']}\n\n"
        
        return response
    
    # Interactive exercise design
    elif "interactive" in prompt_lower or "exercise" in prompt_lower:
        topic = extract_topic(prompt)
        
        response = f"## Interactive Exercise: {topic.title()}\n\n"
        response += f"### Exercise Type: Problem-Solving Activity\n\n"
        response += f"**Objective:** Apply {topic} concepts through hands-on practice\n\n"
        response += f"**Instructions:**\n"
        response += f"1. Review the {topic} scenario presented\n"
        response += f"2. Identify key elements and constraints\n"
        response += f"3. Apply learned principles to solve the problem\n"
        response += f"4. Explain your reasoning and methodology\n\n"
        response += f"**Materials Needed:**\n- Worksheet or digital platform\n- Reference materials\n- Calculator (if applicable)\n\n"
        response += f"**Assessment Criteria:**\n- Problem identification (25%)\n- Solution approach (35%)\n- Accuracy (25%)\n- Explanation quality (15%)\n\n"
        response += f"**Accessibility Features:**\n- Clear instructions with step-by-step guidance\n- Multiple solution pathways accepted\n- Visual and text-based options provided"
        
        return response
    
    # File operations
    elif "save" in prompt_lower or "write file" in prompt_lower:
        return "Please specify the filename and content you'd like to save."
    
    elif "read file" in prompt_lower or "load" in prompt_lower:
        return "Please specify the filename you'd like to read."
    
    # Calculator
    elif "calculate" in prompt_lower or any(op in prompt for op in ['+', '-', '*', '/', '=']):
        expression = extract_calculation(prompt)
        if expression:
            result = calculator(expression)
            return f"Calculation result: {result}"
        return "Please provide a mathematical expression to calculate."
    
    # Accessibility check
    elif "accessibility" in prompt_lower or "accessible" in prompt_lower:
        return "Please provide the content you'd like me to check for accessibility compliance."
    
    # General course content creation
    elif "create" in prompt_lower and ("course" in prompt_lower or "content" in prompt_lower):
        topic = extract_topic(prompt)
        
        response = f"## Course Content Plan: {topic.title()}\n\n"
        response += f"### Week Overview\n"
        response += f"**Topic:** {topic.title()}\n"
        response += f"**Duration:** 1 Week (5 days)\n\n"
        
        # Generate learning objectives
        objectives = generate_learning_objectives(topic, "intermediate", "5 days")
        response += f"### Learning Objectives\n"
        for i, obj in enumerate(objectives, 1):
            response += f"{i}. {obj}\n"
        
        response += f"\n### Daily Breakdown\n"
        days = ["Introduction & Fundamentals", "Core Concepts", "Practical Applications", "Advanced Topics", "Review & Assessment"]
        for i, day in enumerate(days, 1):
            response += f"**Day {i}:** {day}\n"
        
        response += f"\n### Assessment Strategy\n"
        response += f"- Daily quizzes (20%)\n- Mid-week assignment (30%)\n- Final project (35%)\n- Participation (15%)\n\n"
        
        # Check accessibility
        issues = check_accessibility(response)
        response += f"### Accessibility Notes\n"
        for issue in issues:
            response += f"- {issue}\n"
        
        return response
    
    else:
        return """I can help you create course content! Try these commands:

**Learning Objectives:**
- "Create learning objectives for machine learning basics"
- "Generate objectives for beginner Python programming"

**Assessments:**
- "Generate 10 quiz questions about photosynthesis"
- "Create 5 multiple choice questions on algebra"

**Interactive Exercises:**
- "Design an interactive exercise for algebra students"
- "Create a hands-on activity for chemistry lab"

**Course Planning:**
- "Create a week of lessons on machine learning basics"
- "Plan a course on web development fundamentals"

**Tools:**
- "Check accessibility of my content"
- "Calculate 25 * 4 + 10"
- "Save content to file"
"""

def extract_topic(prompt):
    # Simple topic extraction
    words = prompt.lower().split()
    topics = []
    skip_words = {'create', 'generate', 'design', 'about', 'on', 'for', 'the', 'a', 'an', 'of', 'in', 'to', 'and', 'or'}
    
    for i, word in enumerate(words):
        if word in ['about', 'on', 'for'] and i + 1 < len(words):
            topic_words = []
            for j in range(i + 1, len(words)):
                if words[j] not in skip_words:
                    topic_words.append(words[j])
                else:
                    break
            if topic_words:
                return ' '.join(topic_words)
    
    # Fallback: look for common academic subjects
    subjects = ['machine learning', 'python', 'algebra', 'chemistry', 'biology', 'physics', 'history', 'english', 'math', 'science']
    for subject in subjects:
        if subject in prompt.lower():
            return subject
    
    return "general topic"

def extract_level(prompt):
    if any(word in prompt.lower() for word in ['beginner', 'basic', 'intro', 'elementary']):
        return "beginner"
    elif any(word in prompt.lower() for word in ['advanced', 'expert', 'senior']):
        return "advanced"
    else:
        return "intermediate"

def extract_duration(prompt):
    if 'week' in prompt.lower():
        return "1 week"
    elif 'day' in prompt.lower():
        return "1 day"
    elif 'month' in prompt.lower():
        return "1 month"
    else:
        return "1 week"

def extract_number(prompt):
    numbers = re.findall(r'\d+', prompt)
    return numbers[0] if numbers else "5"

def extract_assessment_type(prompt):
    if 'multiple choice' in prompt.lower():
        return "multiple choice"
    elif 'true' in prompt.lower() and 'false' in prompt.lower():
        return "true/false"
    elif 'short answer' in prompt.lower() or 'essay' in prompt.lower():
        return "short answer"
    else:
        return "multiple choice"

def extract_calculation(prompt):
    # Extract mathematical expressions
    math_pattern = r'[\d+\-*/().\s]+'
    matches = re.findall(math_pattern, prompt)
    for match in matches:
        if any(op in match for op in ['+', '-', '*', '/']):
            return match.strip()
    return None

if __name__ == "__main__":
    main()