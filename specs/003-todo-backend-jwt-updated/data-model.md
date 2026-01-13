# Data Model: Todo Backend JWT Authentication

## Entity: Task

### Fields
- `id`: UUID (Primary Key, auto-generated)
  - Type: UUID
  - Constraints: Required, Unique, Auto-generated
  - Purpose: Globally unique identifier for the task

- `title`: String
  - Type: String (max 255 characters)
  - Constraints: Required, Min length 1, Max length 255
  - Purpose: The title/description of the task

- `description`: String
  - Type: String (max 1000 characters)
  - Constraints: Optional, Max length 1000
  - Purpose: Detailed description of the task (optional)

- `completed`: Boolean
  - Type: Boolean
  - Constraints: Required, Default: false
  - Purpose: Indicates whether the task is completed

- `user_id`: String
  - Type: String
  - Constraints: Required, Indexed
  - Purpose: Foreign key to identify the user who owns this task (extracted from JWT)

- `created_at`: DateTime
  - Type: DateTime
  - Constraints: Required, Auto-generated
  - Purpose: Timestamp when the task was created

- `updated_at`: DateTime
  - Type: DateTime
  - Constraints: Required, Auto-generated, Updates on change
  - Purpose: Timestamp when the task was last updated

### Relationships
- Task belongs to one User (via user_id extracted from JWT)
- User has many Tasks (one-to-many relationship)

### Validation Rules
- Title must be between 1-255 characters
- Description must be 0-1000 characters if provided
- Completed must be a boolean value
- user_id must match the authenticated user's ID from JWT
- created_at and updated_at are automatically managed

### Indexes
- Primary key: id (UUID)
- Secondary index: user_id (for efficient user-specific queries)
- Composite index: (user_id, created_at) for efficient sorting and filtering

## Entity: User (Implicit)

### Notes
- User identity is managed by Better Auth
- User information is extracted from JWT token
- No explicit User table needed as authentication is handled externally
- user_id is the only user-related information stored with tasks