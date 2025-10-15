import uuid

class Person:
    """Represents an individual in the family tree."""

    def __init__(self, name: str):
        # Generate a unique ID for each person
        self.id = str(uuid.uuid4())
        self.name = name
        # Store IDs of related people
        self.parents = set()
        self.children = set()
        self.spouse = None

    def __repr__(self):
        """String representation for debugging."""
        return f"Person(name='{self.name}', id='{self.id[:8]}...')"

    def display_info(self):
        """Prints a summary of the person's connections."""
        print(f"\n--- {self.name}'s Connections ---")
        print(f"ID: {self.id}")
        
        # Display spouse if available
        spouse_name = self.spouse.name if self.spouse else "None"
        print(f"Spouse: {spouse_name}")

        # Display parents
        parent_names = [p.name for p in self.parents if p]
        print(f"Parents: {', '.join(parent_names) if parent_names else 'None'}")

        # Display children
        child_names = [c.name for c in self.children if c]
        print(f"Children: {', '.join(child_names) if child_names else 'None'}")


class FamilyTree:
    """Manages the collection of people and their relationships."""

    def __init__(self):
        # Dictionary to store Person objects, indexed by their name for easy access
        self.people = {}

    def add_person(self, name: str) -> Person:
        """Creates and adds a new Person to the tree if they don't already exist."""
        if name in self.people:
            print(f"Warning: {name} already exists in the tree.")
            return self.people[name]
        
        new_person = Person(name)
        self.people[name] = new_person
        print(f"Added {name} (ID: {new_person.id[:8]}...) to the tree.")
        return new_person

    def add_parent_child(self, parent_name: str, child_name: str):
        """Establishes a parent-child relationship."""
        
        parent = self.people.get(parent_name)
        child = self.people.get(child_name)

        if not parent or not child:
            print(f"Error: Could not establish relationship. Ensure both '{parent_name}' and '{child_name}' exist.")
            return

        # Link from parent to child
        parent.children.add(child)
        # Link from child to parent
        child.parents.add(parent)
        print(f"Relationship established: {parent_name} is a parent of {child_name}.")

    def add_spouse(self, name1: str, name2: str):
        """Establishes a spousal relationship (assumed mutual)."""
        
        p1 = self.people.get(name1)
        p2 = self.people.get(name2)

        if not p1 or not p2:
            print(f"Error: Could not establish spouse relationship. Ensure both '{name1}' and '{name2}' exist.")
            return
        
        p1.spouse = p2
        p2.spouse = p1
        print(f"Spouse relationship established: {name1} and {name2}.")


# --- Example Usage ---
if __name__ == "__main__":
    
    # 1. Initialize the tree
    tree = FamilyTree()
    print("--- Initializing Family Tree ---")

    # 2. Add family members (using the names you shared as inspiration!)
    richard = tree.add_person("Richard")
    sarah = tree.add_person("Sarah (Wife)")
    emily = tree.add_person("Emily (Daughter)")
    george = tree.add_person("George (Father)")
    mary = tree.add_person("Mary (Mother)")
    greg = tree.add_person("Greg (Brother)")
    
    # 3. Define relationships
    
    # Spouses
    tree.add_spouse(richard.name, sarah.name)
    
    # Parents & Children
    tree.add_parent_child(george.name, richard.name)
    tree.add_parent_child(mary.name, richard.name)
    tree.add_parent_child(george.name, greg.name)
    tree.add_parent_child(mary.name, greg.name)
    
    # Children to the couple
    tree.add_parent_child(richard.name, emily.name)
    tree.add_parent_child(sarah.name, emily.name)

    print("\n" + "="*40)
    print("      FAMILY TREE REPORT")
    print("="*40)
    
    # 4. Display information for key members
    
    # Display Richard's connections
    richard.display_info()
    
    # Display Emily's connections (showing parents)
    emily.display_info()
    
    # Display George's connections (showing spouse and children)
    george.display_info()
    
    # Example of a person with no relations (yet)
    greg.display_info()
    
    print("\n--- Raw Data Check ---")
    print(f"Total people in tree: {len(tree.people)}")
    # print(tree.people) # Uncomment to see the full dictionary of objects
    

