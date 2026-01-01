"""
Intelligence algorithms and entities for the Todo application.

This module contains all intelligence-related algorithms including:
- Pattern recognition for task suggestions
- Content analysis for smart prioritization
- Clustering algorithms for task grouping
- Predictive algorithms for deadline analysis
"""

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional, Tuple
from collections import Counter
from src.domain.models import Task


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


@dataclass
class TaskGroup:
    """Represents a group of related tasks identified by intelligence system"""
    id: str
    name: str
    task_ids: List[int]  # IDs of tasks in this group
    grouping_method: str  # "content_similarity", "category", "project", "user_defined"
    description: Optional[str] = None
    similarity_score: Optional[float] = None  # Average similarity within group
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    user_confirmed: bool = False  # Whether user confirmed this group
    active: bool = True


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


@dataclass
class AnalyticsReport:
    """Represents insights and predictions from analyzing user task patterns"""
    id: str
    report_type: str  # "completion_prediction", "deadline_analysis", "productivity_insights"
    generated_at: datetime
    metrics: Dict[str, Any]  # Specific metrics for this report type
    insights: List[str]  # Human-readable insights
    recommendations: List[str]  # Actionable recommendations
    user_id: Optional[str] = None  # For multi-user support if needed
    validity_period: Optional[timedelta] = None  # How long this report is relevant


class PatternRecognitionAlgorithms:
    """Collection of algorithms for recognizing patterns in task data."""

    @staticmethod
    def analyze_time_patterns(tasks: List[Task]) -> Dict[str, Any]:
        """Analyze time-based patterns in task creation and completion."""
        if not tasks:
            return {}

        # Group tasks by day of week and hour of day
        day_counts = Counter()
        hour_counts = Counter()

        for task in tasks:
            if task.created_at:
                day_counts[task.created_at.weekday()] += 1  # 0=Monday, 6=Sunday
                hour_counts[task.created_at.hour] += 1

        # Find most common days and hours
        most_common_day = day_counts.most_common(1)[0][0] if day_counts else None
        most_common_hour = hour_counts.most_common(1)[0][0] if hour_counts else None

        return {
            'most_common_day': most_common_day,
            'most_common_hour': most_common_hour,
            'day_distribution': dict(day_counts),
            'hour_distribution': dict(hour_counts)
        }

    @staticmethod
    def identify_time_based_patterns(tasks: List[Task]) -> List[TaskPattern]:
        """Identifies recurring time-based patterns in task creation."""
        if not tasks:
            return []

        # Group tasks by time patterns
        daily_patterns = Counter()
        weekly_patterns = Counter()
        monthly_patterns = Counter()

        for task in tasks:
            if task.created_at:
                # Daily pattern: hour of day
                daily_patterns[task.created_at.hour] += 1
                # Weekly pattern: day of week
                weekly_patterns[task.created_at.weekday()] += 1
                # Monthly pattern: day of month
                monthly_patterns[task.created_at.day] += 1

        patterns = []

        # Create patterns for frequently occurring time slots
        for hour, count in daily_patterns.items():
            if count > 1:  # If this hour appears more than once
                pattern_id = f"time_daily_{hour}"
                patterns.append(TaskPattern(
                    id=pattern_id,
                    pattern_type="time_based",
                    pattern_data={
                        "time_unit": "hour",
                        "value": hour,
                        "frequency": count
                    },
                    creation_timestamps=[task.created_at for task in tasks if task.created_at and task.created_at.hour == hour],
                    completion_rates=[1.0 if task.completed else 0.0 for task in tasks if task.created_at and task.created_at.hour == hour],
                    user_preference_score=0.5,  # Default score
                    last_detected=datetime.now(),
                    confidence=min(count / len(tasks), 1.0)  # Confidence based on frequency
                ))

        for day, count in weekly_patterns.items():
            if count > 1:  # If this day appears more than once
                pattern_id = f"time_weekly_{day}"
                patterns.append(TaskPattern(
                    id=pattern_id,
                    pattern_type="time_based",
                    pattern_data={
                        "time_unit": "weekday",
                        "value": day,
                        "frequency": count
                    },
                    creation_timestamps=[task.created_at for task in tasks if task.created_at and task.created_at.weekday() == day],
                    completion_rates=[1.0 if task.completed else 0.0 for task in tasks if task.created_at and task.created_at.weekday() == day],
                    user_preference_score=0.5,  # Default score
                    last_detected=datetime.now(),
                    confidence=min(count / len(tasks), 1.0)  # Confidence based on frequency
                ))

        return patterns

    @staticmethod
    def analyze_content_patterns(tasks: List[Task]) -> Dict[str, Any]:
        """Analyze content-based patterns in task titles and descriptions."""
        if not tasks:
            return {}

        # Extract keywords from titles and descriptions
        all_keywords = []
        for task in tasks:
            title_words = task.title.lower().split() if task.title else []
            desc_words = task.description.lower().split() if task.description else []
            all_keywords.extend(title_words)
            all_keywords.extend(desc_words)

        # Count keyword frequencies
        keyword_counts = Counter(all_keywords)

        return {
            'frequent_keywords': keyword_counts.most_common(10),
            'keyword_frequency': dict(keyword_counts)
        }

    @staticmethod
    def identify_content_based_patterns(tasks: List[Task]) -> List[TaskPattern]:
        """Identifies recurring content-based patterns in task titles and descriptions."""
        if not tasks:
            return []

        # Extract and analyze content patterns
        title_words = []
        desc_words = []

        for task in tasks:
            if task.title:
                title_words.extend(task.title.lower().split())
            if task.description:
                desc_words.extend(task.description.lower().split())

        # Count word frequencies
        title_word_counts = Counter(title_words)
        desc_word_counts = Counter(desc_words)

        patterns = []

        # Identify frequently occurring words in titles that might indicate recurring tasks
        for word, count in title_word_counts.items():
            if count > 1 and len(word) > 2:  # Only consider words that appear more than once and are longer than 2 chars
                pattern_id = f"content_title_{word}"
                patterns.append(TaskPattern(
                    id=pattern_id,
                    pattern_type="content_based",
                    pattern_data={
                        "content_type": "title_word",
                        "word": word,
                        "frequency": count,
                        "context": "title"
                    },
                    creation_timestamps=[task.created_at for task in tasks if task.title and word in task.title.lower()],
                    completion_rates=[1.0 if task.completed else 0.0 for task in tasks if task.title and word in task.title.lower()],
                    user_preference_score=0.5,  # Default score
                    last_detected=datetime.now(),
                    confidence=min(count / len(tasks), 1.0)  # Confidence based on frequency
                ))

        # Identify frequently occurring words in descriptions
        for word, count in desc_word_counts.items():
            if count > 1 and len(word) > 2:  # Only consider words that appear more than once and are longer than 2 chars
                pattern_id = f"content_desc_{word}"
                patterns.append(TaskPattern(
                    id=pattern_id,
                    pattern_type="content_based",
                    pattern_data={
                        "content_type": "description_word",
                        "word": word,
                        "frequency": count,
                        "context": "description"
                    },
                    creation_timestamps=[task.created_at for task in tasks if task.description and word in task.description.lower()],
                    completion_rates=[1.0 if task.completed else 0.0 for task in tasks if task.description and word in task.description.lower()],
                    user_preference_score=0.5,  # Default score
                    last_detected=datetime.now(),
                    confidence=min(count / len(tasks), 1.0)  # Confidence based on frequency
                ))

        # Identify recurring task categories
        category_counts = Counter([task.category for task in tasks if task.category])
        for category, count in category_counts.items():
            if count > 1:
                pattern_id = f"content_category_{category}"
                patterns.append(TaskPattern(
                    id=pattern_id,
                    pattern_type="content_based",
                    pattern_data={
                        "content_type": "category",
                        "category": category,
                        "frequency": count
                    },
                    creation_timestamps=[task.created_at for task in tasks if task.category == category],
                    completion_rates=[1.0 if task.completed else 0.0 for task in tasks if task.category == category],
                    user_preference_score=0.5,  # Default score
                    last_detected=datetime.now(),
                    confidence=min(count / len(tasks), 1.0)  # Confidence based on frequency
                ))

        return patterns


class ContentAnalysisAlgorithms:
    """Collection of algorithms for analyzing task content."""

    # Predefined lists for priority keywords
    URGENT_KEYWORDS = [
        'urgent', 'asap', 'immediate', 'critical', 'emergency', 'important',
        'deadline', 'today', 'now', 'priority', 'crucial', 'vital', 'essential'
    ]

    @classmethod
    def analyze_task_content(cls, title: str, description: Optional[str] = None) -> Dict[str, Any]:
        """Analyze content to suggest appropriate priority and other insights."""
        content = f"{title} {description or ''}".lower()

        # Check for urgency keywords
        urgency_keywords_found = []
        for keyword in cls.URGENT_KEYWORDS:
            if keyword in content:
                urgency_keywords_found.append(keyword)

        # Calculate urgency score based on keywords found
        urgency_score = len(urgency_keywords_found) / len(cls.URGENT_KEYWORDS)

        return {
            'urgency_keywords': urgency_keywords_found,
            'urgency_score': min(urgency_score, 1.0),  # Cap at 1.0
            'content_length': len(content.split())
        }

    @classmethod
    def suggest_priority_from_content(cls, title: str, description: Optional[str] = None) -> str:
        """Suggest priority based on content analysis."""
        analysis = cls.analyze_task_content(title, description)

        if analysis['urgency_score'] >= 0.3:  # If 30% of urgency keywords are present
            return 'high'
        elif analysis['urgency_score'] >= 0.1:  # If 10% of urgency keywords are present
            return 'medium'
        else:
            return 'medium'  # Default to medium if no strong urgency indicators


class ClusteringAlgorithms:
    """Collection of algorithms for grouping similar tasks."""

    @staticmethod
    def calculate_string_similarity(str1: str, str2: str) -> float:
        """Calculate similarity between two strings using a simple algorithm."""
        if not str1 or not str2:
            return 0.0

        s1, s2 = str1.lower(), str2.lower()
        if s1 == s2:
            return 1.0

        # Calculate Jaccard similarity of word sets
        words1 = set(s1.split())
        words2 = set(s2.split())

        intersection = len(words1.intersection(words2))
        union = len(words1.union(words2))

        if union == 0:
            return 0.0

        return intersection / union

    @staticmethod
    def calculate_task_similarity(task1: Task, task2: Task) -> float:
        """Calculate similarity between two tasks based on title, category, and description."""
        title_sim = ClusteringAlgorithms.calculate_string_similarity(task1.title, task2.title)
        category_sim = 1.0 if task1.category == task2.category else 0.0
        desc_sim = ClusteringAlgorithms.calculate_string_similarity(
            task1.description or "",
            task2.description or ""
        )

        # Weighted average: title is most important, then description, then category
        return (title_sim * 0.5) + (desc_sim * 0.3) + (category_sim * 0.2)

    @staticmethod
    def group_tasks_by_similarity(tasks: List[Task], threshold: float = 0.3) -> List[TaskGroup]:
        """Group tasks based on content similarity."""
        if len(tasks) < 2:
            return []

        groups = []
        ungrouped_tasks = tasks[:]

        while ungrouped_tasks:
            current_task = ungrouped_tasks.pop(0)
            current_group = [current_task]

            # Find similar tasks
            remaining_tasks = []
            for task in ungrouped_tasks:
                similarity = ClusteringAlgorithms.calculate_task_similarity(current_task, task)
                if similarity >= threshold:
                    current_group.append(task)
                else:
                    remaining_tasks.append(task)

            # Create a group if we have more than one task
            if len(current_group) > 1:
                group_id = f"group_{current_task.id}_{len(groups)+1}"
                group_name = f"Group related to '{current_group[0].title[:20]}...'"

                group = TaskGroup(
                    id=group_id,
                    name=group_name,
                    task_ids=[task.id for task in current_group],
                    grouping_method="content_similarity",
                    similarity_score=sum(
                        ClusteringAlgorithms.calculate_task_similarity(current_group[i], current_group[j])
                        for i in range(len(current_group))
                        for j in range(i+1, len(current_group))
                    ) / len(current_group) if len(current_group) > 1 else 1.0
                )
                groups.append(group)

            ungrouped_tasks = remaining_tasks

        return groups


class SuggestionGenerationAlgorithms:
    """Collection of algorithms for generating task suggestions based on patterns."""

    @staticmethod
    def generate_task_suggestions(
        historical_tasks: List[Task],
        detected_patterns: List[TaskPattern],
        config: IntelligenceConfig
    ) -> List[Task]:
        """Generate task suggestions based on historical patterns and user configuration."""

        suggestions = []

        # Filter patterns based on user configuration
        time_patterns = [p for p in detected_patterns if p.pattern_type == "time_based" and config.time_based_suggestions_enabled]
        content_patterns = [p for p in detected_patterns if p.pattern_type == "content_based" and config.content_based_suggestions_enabled]

        # Generate time-based suggestions
        for pattern in time_patterns:
            if pattern.confidence >= config.suggestion_threshold:
                suggested_tasks = SuggestionGenerationAlgorithms._generate_time_based_suggestions(
                    pattern, historical_tasks, config
                )
                suggestions.extend(suggested_tasks)

        # Generate content-based suggestions
        for pattern in content_patterns:
            if pattern.confidence >= config.suggestion_threshold:
                suggested_tasks = SuggestionGenerationAlgorithms._generate_content_based_suggestions(
                    pattern, historical_tasks, config
                )
                suggestions.extend(suggested_tasks)

        # Limit to max suggestions per session
        suggestions = suggestions[:config.max_suggestions_per_session]

        # Add intelligence metadata to suggestions
        for i, task in enumerate(suggestions):
            task.is_suggested = True
            task.suggested_by = "pattern_recognition"
            task.confidence_score = min(0.8, 0.5 + (i * 0.1))  # Decreasing confidence for later suggestions

        return suggestions

    @staticmethod
    def _generate_time_based_suggestions(pattern: TaskPattern, historical_tasks: List[Task], config: IntelligenceConfig) -> List[Task]:
        """Generate suggestions based on time patterns."""
        suggestions = []

        # Find tasks that match this time pattern to use as templates
        matching_tasks = [task for task in historical_tasks if SuggestionGenerationAlgorithms._matches_time_pattern(task, pattern)]

        for task in matching_tasks:
            # Create a new task based on the historical task
            # Adjust the due date to the predicted time pattern
            suggested_task = SuggestionGenerationAlgorithms._create_suggested_task(task, pattern)
            suggestions.append(suggested_task)

        return suggestions

    @staticmethod
    def _matches_time_pattern(task: Task, pattern: TaskPattern) -> bool:
        """Check if a task matches a time-based pattern."""
        if not task.created_at:
            return False

        pattern_data = pattern.pattern_data
        time_unit = pattern_data.get("time_unit")
        value = pattern_data.get("value")

        if time_unit == "hour" and task.created_at.hour == value:
            return True
        elif time_unit == "weekday" and task.created_at.weekday() == value:
            return True

        return False

    @staticmethod
    def _generate_content_based_suggestions(pattern: TaskPattern, historical_tasks: List[Task], config: IntelligenceConfig) -> List[Task]:
        """Generate suggestions based on content patterns."""
        suggestions = []

        # Find tasks that match this content pattern to use as templates
        matching_tasks = [task for task in historical_tasks if SuggestionGenerationAlgorithms._matches_content_pattern(task, pattern)]

        for task in matching_tasks:
            # Create a variation of the task title/description based on the pattern
            suggested_task = SuggestionGenerationAlgorithms._create_content_suggested_task(task, pattern)
            suggestions.append(suggested_task)

        return suggestions

    @staticmethod
    def _matches_content_pattern(task: Task, pattern: TaskPattern) -> bool:
        """Check if a task matches a content-based pattern."""
        pattern_data = pattern.pattern_data
        content_type = pattern_data.get("content_type")
        word = pattern_data.get("word")
        category = pattern_data.get("category")

        if content_type == "title_word" and word and task.title and word in task.title.lower():
            return True
        elif content_type == "description_word" and word and task.description and word in task.description.lower():
            return True
        elif content_type == "category" and category and task.category == category:
            return True

        return False

    @staticmethod
    def _create_suggested_task(original_task: Task, pattern: TaskPattern) -> Task:
        """Create a suggested task based on an original task and time pattern."""
        # Create a new task with similar content but adjusted timing
        import uuid
        new_id = hash(original_task.title + str(datetime.now())) % 100000  # Simple ID generation

        # Adjust due date based on time pattern
        new_due_date = SuggestionGenerationAlgorithms._adjust_due_date_for_pattern(original_task, pattern)

        suggested_task = Task(
            id=new_id,
            title=original_task.title,
            description=original_task.description,
            priority=original_task.priority,
            category=original_task.category,
            due_date=new_due_date,
            # Other fields will be initialized by __post_init__
        )

        return suggested_task

    @staticmethod
    def _create_content_suggested_task(original_task: Task, pattern: TaskPattern) -> Task:
        """Create a suggested task based on an original task and content pattern."""
        import uuid
        new_id = hash(original_task.title + str(datetime.now())) % 100000  # Simple ID generation

        suggested_task = Task(
            id=new_id,
            title=original_task.title,
            description=original_task.description,
            priority=original_task.priority,
            category=original_task.category,
            due_date=original_task.due_date,
            # Other fields will be initialized by __post_init__
        )

        return suggested_task

    @staticmethod
    def _adjust_due_date_for_pattern(original_task: Task, pattern: TaskPattern) -> Optional[datetime]:
        """Adjust due date based on the identified time pattern."""
        pattern_data = pattern.pattern_data
        time_unit = pattern_data.get("time_unit")
        value = pattern_data.get("value")

        now = datetime.now()

        if time_unit == "hour":
            # Suggest for the same hour today or tomorrow if it's already past that hour
            target_hour = value
            if now.hour >= target_hour:
                # Set for tomorrow at the target hour
                target_date = now.replace(hour=target_hour, minute=0, second=0, microsecond=0) + timedelta(days=1)
            else:
                # Set for today at the target hour
                target_date = now.replace(hour=target_hour, minute=0, second=0, microsecond=0)
        elif time_unit == "weekday":
            # Suggest for the next occurrence of this weekday
            target_weekday = value
            days_ahead = target_weekday - now.weekday()
            if days_ahead <= 0:  # Target day already happened this week
                days_ahead += 7
            target_date = (now + timedelta(days=days_ahead)).replace(hour=9, minute=0, second=0, microsecond=0)  # Default to 9 AM
        else:
            target_date = original_task.due_date  # Keep original if no clear adjustment

        return target_date


class PredictiveAlgorithms:
    """Collection of algorithms for predictive analytics."""

    @staticmethod
    def predict_completion_probability(task: Task, user_history: List[Task] = None) -> float:
        """Predict probability of task completion based on various factors."""
        # Base probability is around 0.7 (70%)
        probability = 0.7

        # Adjust based on priority (higher priority tasks more likely to be completed)
        if task.priority == "high":
            probability += 0.1
        elif task.priority == "low":
            probability -= 0.1

        # Adjust based on due date proximity (tasks with closer deadlines may be less likely to be completed if too close)
        if task.due_date:
            days_until_due = (task.due_date - datetime.now()).days
            if days_until_due < 1:  # Overdue or due today
                probability -= 0.2
            elif days_until_due < 3:  # Due in next few days
                probability += 0.05
            elif days_until_due > 30:  # Due in a month or more
                probability -= 0.1

        # Adjust based on category (some categories may have different completion rates)
        if task.category and task.category.lower() in ["personal", "hobby"]:
            probability -= 0.1  # Personal tasks often have lower completion rates
        elif task.category and task.category.lower() in ["work", "urgent"]:
            probability += 0.05  # Work tasks may have higher completion rates

        # Clamp to valid range
        return max(0.0, min(1.0, probability))

    @staticmethod
    def identify_risk_factors(task: Task) -> List[str]:
        """Identify factors that might cause delays in task completion."""
        risk_factors = []

        # Check for tight deadlines
        if task.due_date:
            days_until_due = (task.due_date - datetime.now()).days
            if days_until_due < 1:
                risk_factors.append("overdue_or_imminent_deadline")
            elif days_until_due < 2:
                risk_factors.append("tight_deadline")

        # Check for high priority (may indicate stress/pressure)
        if task.priority == "high":
            risk_factors.append("high_priority_stress")

        # Check for complex/long titles (might indicate complex task)
        if task.title and len(task.title) > 50:
            risk_factors.append("complex_long_title")

        return risk_factors