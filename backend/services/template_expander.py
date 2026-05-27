import logging

logger = logging.getLogger(__name__)

class TemplateExpander:
    @staticmethod
    def expand_template(template_path: str, destination_path: str, context: dict) -> None:
        """
        Stub to expand customized template code from the assignment template into student repo.
        """
        logger.info(f"Expanding template from {template_path} to {destination_path}")
