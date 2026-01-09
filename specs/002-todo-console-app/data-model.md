# Data Model: Phase I Todo Console App

## Task Entity

### Definition
```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    is_complete: bool = False
    created_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
```

### Fields
- **id**: Unique identifier for the task (integer)
  - Auto-assigned when created
  - Used for user interaction (1-based indexing)
- **title**: Required string representing the task name
  - Minimum length: 1 character
  - Maximum length: 255 characters (reasonable limit)
  - Cannot be empty or whitespace only
- **description**: Optional string with additional task details
  - Can be None if not provided
  - Maximum length: 1000 characters (reasonable limit)
- **is_complete**: Boolean indicating completion status
  - Default: False
  - Can be toggled between True/False
- **created_at**: Timestamp when task was created
  - Auto-assigned to current datetime
  - Used for sorting and tracking

### Validation Rules
1. **Title validation**:
   - Cannot be empty or contain only whitespace
   - Must be ≤ 255 characters
   - Must be a string type

2. **Description validation**:
   - If provided, must be ≤ 1000 characters
   - Can be None

3. **ID validation**:
   - Must be unique within the task list
   - Must be positive integer

4. **Status validation**:
   - Must be boolean type

### State Transitions
- **Creation**: `is_complete = False` (default)
- **Toggle Complete**: `is_complete = True`
- **Toggle Incomplete**: `is_complete = False`

## TaskList Collection

### Definition
```python
from typing import List, Optional
from datetime import datetime

class TaskList:
    def __init__(self):
        self.tasks: List[Task] = []
        self._next_id: int = 1

    @property
    def size(self) -> int:
        return len(self.tasks)

    def get_next_id(self) -> int:
        """Returns the next available ID and increments the counter"""
        next_id = self._next_id
        self._next_id += 1
        return next_id
```

### Operations
1. **Storage**: Maintain ordered list of Task objects
2. **ID Management**: Track next available ID for new tasks
3. **Access**: Provide methods to access tasks by index or ID

### Constraints
- Tasks are stored in the order they are created
- IDs are assigned sequentially starting from 1
- No duplicate IDs allowed
- Maximum of 1000 tasks supported (per spec SC-004)