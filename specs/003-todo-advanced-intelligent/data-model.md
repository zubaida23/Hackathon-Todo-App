# Data Model: Todo App - Advanced Level (Intelligent Features)

**Feature**: 003-todo-advanced-intelligent
**Date**: 2025-12-31
**Input**: Feature specification from `/specs/003-todo-advanced-intelligent/spec.md`

## Overview

This document defines the data model extensions required for intelligent features in the todo application. The design maintains backward compatibility with existing data structures while adding intelligence-specific fields and relationships.

## Core Entities

### 1. Extended Task Entity

**Location**: `src/domain/models.py` (extends existing Task)

```python
@dataclass
class Task:
    # Existing fields from basic/intermediate levels
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    priority: str = "medium"  # high, medium, low
    category: Optional[str] = None
    due_date: Optional[datetime] = None
    created_at: datetime = None
    updated_at: datetime = None

    # New intelligence-related fields
    suggested_by: Optional[str] = None      # Source of suggestion (if task was suggested)
    confidence_score: Optional[float] = None  # Confidence in suggestion (0.0-1.0)
    is_suggested: bool = False              # Whether this task was system-suggested
    parent_group_id: Optional[str] = None   # ID of group this task belongs to
    similarity_score: Optional[float] = None # Score for similarity to other tasks in group
    predicted_completion_probability: Optional[float] = None # Predicted chance of completion
    risk_factors: Optional[List[str]] = None # Factors that might cause delay
```

**Behavior Changes**:
- `mark_complete()` now updates intelligence metrics
- New methods for calculating similarity and group membership
- Methods for handling confidence scores and predictions

### 2. TaskPattern Entity

**Location**: `src/domain/intelligence.py`

```python
@dataclass
class TaskPattern:
    """Represents a recurring pattern in task creation/completion behavior"""
    id: str
    pattern_type: str  # "time_based", "content_based", "frequency_based", "context_based"
    pattern_data: Dict[str, Any]  # Specific data for the pattern type
    creation_timestamps: List[datetime]  # Times when similar tasks were created
    completion_rates: List[float]  # Completion rates for tasks matching this pattern
    user_preference_score: float  # How often user accepts suggestions from this pattern
    last_detected: datetime
    confidence: float  # Confidence in this pattern's accuracy
    active: bool = True
```

**Relationships**:
- One-to-many with Tasks (tasks that match this pattern)
- Used by IntelligenceService for suggestion generation

### 3. TaskGroup Entity

**Location**: `src/domain/intelligence.py`

```python
@dataclass
class TaskGroup:
    """Represents a group of related tasks identified by intelligence system"""
    id: str
    name: str
    description: Optional[str] = None
    task_ids: List[int]  # IDs of tasks in this group
    grouping_method: str  # "content_similarity", "category", "project", "user_defined"
    similarity_score: Optional[float] = None  # Average similarity within group
    created_at: datetime = None
    updated_at: datetime = None
    user_confirmed: bool = False  # Whether user confirmed this group
    active: bool = True
```

**Behavior**:
- Methods for adding/removing tasks from group
- Methods for calculating group metrics
- Methods for suggesting new tasks for the group

### 4. IntelligenceConfig Entity

**Location**: `src/domain/intelligence.py`

```python
@dataclass
class IntelligenceConfig:
    """User configuration for intelligent features"""
    enable_task_suggestions: bool = True
    enable_smart_prioritization: bool = True
    enable_intelligent_grouping: bool = True
    enable_predictive_analytics: bool = True
    suggestion_threshold: float = 0.6  # Minimum confidence to suggest
    grouping_threshold: float = 0.5   # Minimum similarity to group
    max_suggestions_per_session: int = 5  # Max suggestions to show at once
    time_based_suggestions_enabled: bool = True  # Enable time-pattern suggestions
    content_based_suggestions_enabled: bool = True  # Enable content-pattern suggestions
    updated_at: datetime = None
```

**Behavior**:
- Methods for validating configuration values
- Methods for updating configuration with validation

### 5. AnalyticsReport Entity

**Location**: `src/domain/intelligence.py`

```python
@dataclass
class AnalyticsReport:
    """Represents insights and predictions from analyzing user task patterns"""
    id: str
    report_type: str  # "completion_prediction", "deadline_analysis", "productivity_insights"
    generated_at: datetime
    user_id: Optional[str] = None  # For multi-user support if needed
    metrics: Dict[str, Any]  # Specific metrics for this report type
    insights: List[str]  # Human-readable insights
    recommendations: List[str]  # Actionable recommendations
    validity_period: Optional[timedelta] = None  # How long this report is relevant
```

## Relationships

```
[Task] 1---* [TaskPattern] (tasks matching patterns)
[Task] 1---1 [TaskGroup] (membership in group)
[Task] 1---1 [AnalyticsReport] (for predictive reports)
[IntelligenceConfig] 1---* [AnalyticsReport] (config affects reports)
```

## Key Attributes and Constraints

### Task Entity Extensions
- `confidence_score`: Float between 0.0 and 1.0, represents system confidence in suggestions
- `is_suggested`: Boolean indicating if task was system-generated
- `parent_group_id`: String ID of group, nullable for ungrouped tasks
- `predicted_completion_probability`: Float between 0.0 and 1.0

### TaskPattern Entity
- `pattern_type`: Enum with specific values for different pattern types
- `confidence`: Float between 0.0 and 1.0, based on pattern consistency
- `user_preference_score`: Float between 0.0 and 1.0, based on user acceptance rate

### TaskGroup Entity
- `grouping_method`: Enum indicating how tasks were grouped
- `similarity_score`: Average similarity between tasks in group
- `user_confirmed`: Whether user accepted the system's grouping

### IntelligenceConfig Entity
- All features are enabled by default for new users
- Threshold values control sensitivity of suggestions
- Configuration can be updated without affecting existing tasks

## Data Flow

### Suggestion Process
1. IntelligenceService analyzes Task and TaskPattern entities
2. Identifies patterns that suggest new tasks are needed
3. Creates Task with is_suggested=True and confidence_score
4. User can accept/reject the suggested task

### Grouping Process
1. IntelligenceService analyzes Task similarities
2. Creates TaskGroup with related tasks
3. Updates Task entities with parent_group_id
4. User can confirm/reject the grouping

### Analytics Process
1. IntelligenceService analyzes historical Task data
2. Creates AnalyticsReport with insights
3. Reports can inform future suggestions and predictions

## Backward Compatibility

### Existing Data
- All new fields are optional with sensible defaults
- Existing Task entities remain valid without new fields
- No changes required to existing data structures

### Migration Path
- New fields default to None or appropriate default values
- Existing tasks will have null values for new intelligence fields
- No explicit migration required

## Performance Considerations

### Indexing Strategy
- Index on `created_at` and `updated_at` for pattern analysis
- Index on `parent_group_id` for group operations
- Index on `suggested_by` for filtering suggested tasks

### Query Optimization
- Pattern analysis should use efficient algorithms (avoid O(n²) operations)
- Grouping calculations should be cached where possible
- Analytics reports should be generated incrementally

## Validation Rules

### Task Entity
- `confidence_score` must be between 0.0 and 1.0 if not None
- `predicted_completion_probability` must be between 0.0 and 1.0 if not None
- `suggested_by` can only be set if `is_suggested` is True

### TaskPattern Entity
- `confidence` must be between 0.0 and 1.0
- `user_preference_score` must be between 0.0 and 1.0
- `pattern_type` must be one of the defined enum values

### IntelligenceConfig Entity
- Threshold values must be between 0.0 and 1.0
- `max_suggestions_per_session` must be positive

## Extension Points

### Future Enhancements
- Additional pattern types could be added to TaskPattern
- New grouping methods could be added to TaskGroup
- Additional report types could be added to AnalyticsReport
- More sophisticated confidence models could be implemented