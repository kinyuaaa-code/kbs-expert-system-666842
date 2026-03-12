"""
APT 3020B - Knowledge-Based Systems
Practical Assignment: Forward and Backward Chaining Implementation
Student Name: [Elvis Kinyua]
Student ID: [666842]
"""

class CourseExpertSystem:
    def __init__(self):
        """Initialize the knowledge base with facts and rules"""
        self.facts = set()  # Store all known facts
        self.rules = []     # Store rules
        self.rule_counter = 1
        self.initialize_rules()
        
    def initialize_rules(self):
        """Define the rule base for course eligibility"""
        # Rule format: (conditions, conclusion)
        # Each condition is a tuple (fact_type, value)
        # Conclusion is a tuple (fact_type, value)
        
        self.rules = [
            # Rule 1: Programming I + Mathematics I → Eligible for Data Structures
            {
                'id': 1,
                'conditions': [
                    ('completed', 'Programming I'),
                    ('completed', 'Mathematics I')
                ],
                'conclusion': ('eligible', 'Data Structures'),
                'description': 'If completed Programming I and Mathematics I'
            },
            
            # Rule 2: Data Structures + Computer Organization → Eligible for Algorithms
            {
                'id': 2,
                'conditions': [
                    ('completed', 'Data Structures'),
                    ('completed', 'Computer Organization')
                ],
                'conclusion': ('eligible', 'Algorithms'),
                'description': 'If completed Data Structures and Computer Organization'
            },
            
            # Rule 3: Programming I + Statistics → Eligible for Machine Learning Basics
            {
                'id': 3,
                'conditions': [
                    ('completed', 'Programming I'),
                    ('completed', 'Statistics')
                ],
                'conclusion': ('eligible', 'Machine Learning Basics'),
                'description': 'If completed Programming I and Statistics'
            },
            
            # Rule 4: GPA < 2.5 → Not eligible for advanced courses
            {
                'id': 4,
                'conditions': [
                    ('gpa_range', 'low')  # GPA < 2.5
                ],
                'conclusion': ('status', 'low_gpa_restriction'),
                'description': 'If GPA is below 2.5'
            },
            
            # Rule 5: Algorithms completed + GPA ≥ 3.0 → Eligible for Advanced AI
            {
                'id': 5,
                'conditions': [
                    ('completed', 'Algorithms'),
                    ('gpa_range', 'high')  # GPA ≥ 3.0
                ],
                'conclusion': ('eligible', 'Advanced AI'),
                'description': 'If completed Algorithms and GPA is 3.0 or above'
            },
            
            # Rule 6: Data Structures + GPA ≥ 3.5 → Eligible for Database Systems
            {
                'id': 6,
                'conditions': [
                    ('completed', 'Data Structures'),
                    ('gpa_range', 'excellent')  # GPA ≥ 3.5
                ],
                'conclusion': ('eligible', 'Database Systems'),
                'description': 'If completed Data Structures and GPA is 3.5 or above'
            },
            
            # Rule 7: Low GPA restriction overrides eligibility for advanced courses
            {
                'id': 7,
                'conditions': [
                    ('eligible', 'Advanced AI'),
                    ('status', 'low_gpa_restriction')
                ],
                'conclusion': ('not_eligible', 'Advanced AI'),
                'description': 'Low GPA students cannot take Advanced AI'
            }
        ]
    
    def add_student_fact(self, student_name, completed_courses, gpa):
        """Add student-specific facts to the knowledge base"""
        self.facts = set()  # Reset facts for new student
        
        # Add student name
        self.facts.add(('student', student_name))
        
        # Add completed courses
        for course in completed_courses:
            self.facts.add(('completed', course))
        
        # Add GPA and GPA range
        self.facts.add(('gpa', gpa))
        
        # Determine GPA range
        if gpa < 2.5:
            self.facts.add(('gpa_range', 'low'))
        elif gpa >= 3.5:
            self.facts.add(('gpa_range', 'excellent'))
        elif gpa >= 3.0:
            self.facts.add(('gpa_range', 'high'))
        else:
            self.facts.add(('gpa_range', 'medium'))
    
    def forward_chaining(self):
        """
        Implement forward chaining algorithm
        Returns: set of all inferred facts
        """
        print("\n" + "="*60)
        print("FORWARD CHAINING PROCESS")
        print("="*60)
        
        # Initial facts
        print("\nInitial Facts:")
        for fact in sorted(self.facts):
            print(f"  {fact[0]}: {fact[1]}")
        
        new_facts_inferred = True
        iteration = 1
        
        while new_facts_inferred:
            new_facts_inferred = False
            print(f"\n--- Iteration {iteration} ---")
            
            for rule in self.rules:
                # Check if rule conditions are satisfied
                conditions_met = all(condition in self.facts for condition in rule['conditions'])
                
                # Check if conclusion is already known
                conclusion_not_known = rule['conclusion'] not in self.facts
                
                if conditions_met and conclusion_not_known:
                    print(f"\nRule {rule['id']} fired: {rule['description']}")
                    print(f"  → New fact inferred: {rule['conclusion'][0]}: {rule['conclusion'][1]}")
                    
                    self.facts.add(rule['conclusion'])
                    new_facts_inferred = True
            
            iteration += 1
        
        # Extract eligible courses
        eligible_courses = {fact[1] for fact in self.facts if fact[0] == 'eligible'}
        not_eligible_courses = {fact[1] for fact in self.facts if fact[0] == 'not_eligible'}
        
        print("\n" + "-"*60)
        print("FORWARD CHAINING RESULTS")
        print("-"*60)
        print(f"\nAll inferred facts ({len(self.facts)} total):")
        for fact in sorted(self.facts):
            print(f"  {fact[0]}: {fact[1]}")
        
        print(f"\nEligible Courses: {sorted(eligible_courses) if eligible_courses else 'None'}")
        if not_eligible_courses:
            print(f"Not Eligible (overridden): {sorted(not_eligible_courses)}")
        
        return eligible_courses
    
    def backward_chaining(self, goal):
        """
        Implement backward chaining to prove a goal
        Args: goal tuple (fact_type, value)
        Returns: Boolean indicating if goal is proved
        """
        print("\n" + "="*60)
        print(f"BACKWARD CHAINING: Proving {goal[0]}: {goal[1]}")
        print("="*60)
        
        proved, trace = self._backward_chain(goal, [], set())
        
        print("\n" + "-"*60)
        print("BACKWARD CHAINING RESULT")
        print("-"*60)
        
        if proved:
            print(f"\n✓ PROVED: {goal[0]}: {goal[1]}")
            print("\nProof trace:")
            for step in trace:
                print(f"  {step}")
        else:
            print(f"\n✗ NOT PROVED: {goal[0]}: {goal[1]}")
        
        return proved
    
    def _backward_chain(self, goal, trace, visited):
        """
        Recursive helper for backward chaining
        Returns: (Boolean, trace_list)
        """
        indent = "  " * len(trace)
        print(f"{indent}Checking: {goal[0]}: {goal[1]}")
        
        # Base case 1: Goal is already a known fact
        if goal in self.facts:
            trace.append(f"Fact found: {goal[0]}: {goal[1]}")
            print(f"{indent}✓ Found in facts")
            return True, trace
        
        # Prevent infinite recursion
        if goal in visited:
            print(f"{indent}⚠ Already visited (avoiding cycle)")
            return False, trace
        
        visited.add(goal)
        
        # Find rules that can conclude this goal
        relevant_rules = [rule for rule in self.rules if rule['conclusion'] == goal]
        
        for rule in relevant_rules:
            print(f"{indent}Trying Rule {rule['id']}: {rule['description']}")
            
            # Try to prove all conditions
            all_conditions_proved = True
            rule_trace = trace.copy()
            rule_trace.append(f"Applying Rule {rule['id']} to prove {goal[1]}")
            
            for condition in rule['conditions']:
                proved, condition_trace = self._backward_chain(condition, rule_trace, visited.copy())
                if not proved:
                    all_conditions_proved = False
                    print(f"{indent}  ✗ Failed to prove condition: {condition[0]}: {condition[1]}")
                    break
                rule_trace = condition_trace
            
            if all_conditions_proved:
                rule_trace.append(f"✓ All conditions satisfied → {goal[0]}: {goal[1]} proved")
                print(f"{indent}✓ Rule {rule['id']} successfully proved goal")
                return True, rule_trace
        
        print(f"{indent}✗ Cannot prove {goal[0]}: {goal[1]}")
        return False, trace
    
    def display_student_info(self, student_name, completed_courses, gpa):
        """Display student information"""
        print("\n" + "="*60)
        print("STUDENT INFORMATION")
        print("="*60)
        print(f"Name: {student_name}")
        print(f"Completed Courses: {', '.join(completed_courses)}")
        print(f"GPA: {gpa}")
        
        # Determine academic standing
        if gpa >= 3.5:
            print("Academic Standing: Excellent")
        elif gpa >= 3.0:
            print("Academic Standing: High")
        elif gpa >= 2.5:
            print("Academic Standing: Medium")
        else:
            print("Academic Standing: Low (Restricted)")


def test_case_1():
    """Test Case 1: Student with good GPA and basic prerequisites"""
    print("\n" + "="*60)
    print("TEST CASE 1: Alice - Strong Student")
    print("="*60)
    
    expert_system = CourseExpertSystem()
    
    # Student details
    student_name = "Jane"
    completed_courses = ["Programming I", "Statistics", "Mathematics I"]
    gpa = 3.2
    
    # Display student info
    expert_system.display_student_info(student_name, completed_courses, gpa)
    
    # Add facts
    expert_system.add_student_fact(student_name, completed_courses, gpa)
    
    # Forward chaining
    eligible_courses = expert_system.forward_chaining()
    
    # Backward chaining queries
    print("\n" + "="*60)
    print("BACKWARD CHAINING QUERIES")
    print("="*60)
    
    # Query 1: Is Jane eligible for Machine Learning Basics?
    expert_system.backward_chaining(('eligible', 'Machine Learning Basics'))
    
    # Query 2: Is Jane eligible for Advanced AI?
    expert_system.backward_chaining(('eligible', 'Advanced AI'))
    
    return expert_system


def test_case_2():
    """Test Case 2: Student with low GPA"""
    print("\n" + "="*60)
    print("TEST CASE 2: Bob - Low GPA Student")
    print("="*60)
    
    expert_system = CourseExpertSystem()
    
    # Student details
    student_name = "Daniel"
    completed_courses = ["Programming I", "Mathematics I", "Data Structures", "Computer Organization", "Algorithms"]
    gpa = 2.3
    
    # Display student info
    expert_system.display_student_info(student_name, completed_courses, gpa)
    
    # Add facts
    expert_system.add_student_fact(student_name, completed_courses, gpa)
    
    # Forward chaining
    eligible_courses = expert_system.forward_chaining()
    
    # Backward chaining queries
    print("\n" + "="*60)
    print("BACKWARD CHAINING QUERIES")
    print("="*60)
    
    # Query: Is Daniel eligible for Advanced AI? (Should be overridden by low GPA)
    expert_system.backward_chaining(('eligible', 'Advanced AI'))
    
    return expert_system


def test_case_3():
    """Test Case 3: Excellent student with all prerequisites"""
    print("\n" + "="*60)
    print("TEST CASE 3: Carol - Excellent Student")
    print("="*60)
    
    expert_system = CourseExpertSystem()
    
    # Student details
    student_name = "Sofia"
    completed_courses = ["Programming I", "Mathematics I", "Data Structures", 
                        "Computer Organization", "Algorithms", "Statistics"]
    gpa = 3.8
    
    # Display student info
    expert_system.display_student_info(student_name, completed_courses, gpa)
    
    # Add facts
    expert_system.add_student_fact(student_name, completed_courses, gpa)
    
    # Forward chaining
    eligible_courses = expert_system.forward_chaining()
    
    # Backward chaining queries
    print("\n" + "="*60)
    print("BACKWARD CHAINING QUERIES")
    print("="*60)
    
    # Query 1: Is Sofia eligible for Database Systems?
    expert_system.backward_chaining(('eligible', 'Database Systems'))
    
    # Query 2: Is Sofia eligible for Advanced AI?
    expert_system.backward_chaining(('eligible', 'Advanced AI'))
    
    return expert_system


def bonus_interactive_mode():
    """Bonus: Interactive mode where user inputs data"""
    print("\n" + "="*60)
    print("BONUS: INTERACTIVE MODE")
    print("="*60)
    
    expert_system = CourseExpertSystem()
    
    # Get student information
    print("\nEnter student details:")
    name = input("Student name: ")
    
    print("\nEnter completed courses (one per line, empty line to finish):")
    courses = []
    while True:
        course = input("Course: ").strip()
        if not course:
            break
        courses.append(course)
    
    gpa = float(input("GPA: "))
    
    # Display and process
    expert_system.display_student_info(name, courses, gpa)
    expert_system.add_student_fact(name, courses, gpa)
    
    # Forward chaining
    eligible_courses = expert_system.forward_chaining()
    
    # Interactive queries
    print("\n" + "="*60)
    print("INTERACTIVE QUERY MODE")
    print("="*60)
    print("Enter goals to prove (or 'quit' to exit)")
    print("Format: fact_type:value (e.g., eligible:Advanced AI)")
    
    while True:
        query = input("\nEnter goal: ").strip()
        if query.lower() == 'quit':
            break
        
        try:
            fact_type, value = query.split(':')
            fact_type = fact_type.strip()
            value = value.strip()
            expert_system.backward_chaining((fact_type, value))
        except:
            print("Invalid format. Use: fact_type:value")


def main():
    """Main function to run all test cases"""
    print("="*60)
    print("COURSE ELIGIBILITY EXPERT SYSTEM")
    print("Forward and Backward Chaining Implementation")
    print("="*60)
    
    # Run test cases
    test_case_1()
    test_case_2()
    test_case_3()
    
    # Bonus interactive mode (uncomment to enable)
    # print("\n" + "="*60)
    # print("BONUS FEATURE")
    # print("="*60)
    # run_interactive = input("\nRun interactive mode? (y/n): ").lower()
    # if run_interactive == 'y':
    #     bonus_interactive_mode()
    
    print("\n" + "="*60)
    print("PROGRAM COMPLETED")
    print("="*60)


if __name__ == "__main__":
    main()