"""
Intelligence service for the Todo application.

This service provides intelligent features like task suggestions,
smart prioritization, task grouping, and predictive analytics.
"""

from datetime import datetime
from typing import List, Optional
from src.domain.models import Task
from src.domain.intelligence import (
    IntelligenceConfig,
    TaskPattern,
    TaskGroup,
    AnalyticsReport,
    PatternRecognitionAlgorithms,
    ContentAnalysisAlgorithms,
    ClusteringAlgorithms,
    PredictiveAlgorithms,
    SuggestionGenerationAlgorithms
)
from src.application.repositories import TaskRepository


class IntelligenceService:
    """Service layer for intelligent features in the Todo application."""

    def __init__(self, task_repository: TaskRepository, config: IntelligenceConfig = None):
        self.task_repository = task_repository
        self.config = config or IntelligenceConfig()
        self.pattern_recognition = PatternRecognitionAlgorithms()
        self.content_analysis = ContentAnalysisAlgorithms()
        self.clustering = ClusteringAlgorithms()
        self.predictive = PredictiveAlgorithms()
        self.suggestion_generation = SuggestionGenerationAlgorithms()

    def suggest_tasks(self) -> List[Task]:
        """Generate task suggestions based on historical patterns."""
        if not self.config.enable_task_suggestions:
            return []

        # Get all historical tasks
        all_tasks = self.task_repository.get_all()

        # Identify patterns in historical tasks
        time_patterns = self.pattern_recognition.identify_time_based_patterns(all_tasks)
        content_patterns = self.pattern_recognition.identify_content_based_patterns(all_tasks)

        # Combine all patterns
        all_patterns = time_patterns + content_patterns

        # Generate suggestions based on patterns
        suggestions = self.suggestion_generation.generate_task_suggestions(
            all_tasks,
            all_patterns,
            self.config
        )

        return suggestions

    def suggest_priority(self, title: str, description: Optional[str] = None) -> str:
        """Suggest priority for a new task based on content analysis."""
        if not self.config.enable_smart_prioritization:
            return "medium"  # Default priority

        return self.content_analysis.suggest_priority_from_content(title, description)

    def analyze_task_content(self, title: str, description: Optional[str] = None) -> dict:
        """Analyze task content for insights."""
        return self.content_analysis.analyze_task_content(title, description)

    def group_tasks(self, task_ids: List[int] = None) -> List[TaskGroup]:
        """Group related tasks together based on similarity."""
        if not self.config.enable_intelligent_grouping:
            return []

        # Get tasks to group
        if task_ids:
            tasks = [self.task_repository.get_by_id(task_id) for task_id in task_ids if self.task_repository.get_by_id(task_id)]
        else:
            tasks = self.task_repository.get_all()

        # Group tasks by similarity
        groups = self.clustering.group_tasks_by_similarity(tasks, self.config.grouping_threshold)
        return groups

    def generate_analytics_report(self) -> AnalyticsReport:
        """Generate predictive analytics report based on task history."""
        if not self.config.enable_predictive_analytics:
            # Return an empty report if analytics are disabled
            return AnalyticsReport(
                id="empty_report",
                report_type="empty",
                generated_at=datetime.now(),
                metrics={},
                insights=[],
                recommendations=[]
            )

        all_tasks = self.task_repository.get_all()

        # Calculate completion statistics
        completed_count = len([task for task in all_tasks if task.completed])
        total_count = len(all_tasks)
        completion_rate = completed_count / total_count if total_count > 0 else 0.0

        # Predict completion probabilities for pending tasks
        pending_tasks = [task for task in all_tasks if not task.completed]
        predictions = {}
        for task in pending_tasks:
            prob = self.predictive.predict_completion_probability(task, all_tasks)
            predictions[task.id] = prob

        # Identify risk factors
        risk_tasks = []
        for task in pending_tasks:
            risk_factors = self.predictive.identify_risk_factors(task)
            if risk_factors:
                risk_tasks.append({
                    'task_id': task.id,
                    'task_title': task.title,
                    'risk_factors': risk_factors
                })

        # Generate insights
        insights = [
            f"You have completed {completed_count} out of {total_count} tasks ({completion_rate:.1%} completion rate).",
            f"You have {len(pending_tasks)} pending tasks.",
            f"Based on patterns, you typically complete {completion_rate:.1%} of your tasks."
        ]

        # Generate recommendations
        recommendations = []
        if completion_rate < 0.5:
            recommendations.append("Try breaking larger tasks into smaller, more manageable pieces.")
        if risk_tasks:
            recommendations.append(f"Pay attention to {len(risk_tasks)} tasks that may be at risk of not being completed.")

        report = AnalyticsReport(
            id=f"analytics_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            report_type="productivity_insights",
            generated_at=datetime.now(),
            metrics={
                'completion_rate': completion_rate,
                'total_tasks': total_count,
                'completed_tasks': completed_count,
                'pending_tasks': len(pending_tasks),
                'prediction_accuracy': 0.8,  # Placeholder
                'completion_predictions': predictions
            },
            insights=insights,
            recommendations=recommendations
        )

        return report

    def update_config(self, new_config: IntelligenceConfig) -> None:
        """Update the intelligence configuration."""
        self.config = new_config

    def get_config(self) -> IntelligenceConfig:
        """Get the current intelligence configuration."""
        return self.config