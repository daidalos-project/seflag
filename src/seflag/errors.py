class SeflagError(Exception):
    """Base class for all errors raised by SEFLAG."""


class ConfigError(SeflagError):
    """The evaluation configuration is invalid."""


class MissingDependencyError(SeflagError):
    """An optional package or model required by the configuration is not installed."""


class NotApplicableError(ConfigError):
    """The task cannot be evaluated with the configured dataset or model, e.g. NER on a treebank without entities."""


class DataError(SeflagError):
    """A dataset could not be read or does not contain what the task needs."""


class MissingAnnotationError(DataError):
    """The dataset has no annotation at all for a layer that is needed (e.g. no lemmas)."""

    def __init__(self, message: str, missing: set, present: set):
        super().__init__(message)
        self.missing = missing  # the needed layers (seflag.enums.Layer) the dataset does not have
        self.present = present  # the layers it has


class PredictionError(SeflagError):
    """A backend returned predictions that do not align with its input (wrong number of sentences or tokens)."""
