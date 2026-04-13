import json
from typing import Any
from urllib.parse import unquote

from moto.core.responses import BaseResponse

from .models import DataBrewBackend, databrew_backends


class DataBrewResponse(BaseResponse):
    def __init__(self) -> None:
        super().__init__(service_name="databrew")

    @property
    def databrew_backend(self) -> DataBrewBackend:
        """Return backend instance specific for this region."""
        pass

    # region Recipes
    @property
    def parameters(self) -> dict[str, Any]:  # type: ignore[misc]
        pass

    def create_recipe(self) -> str:
        # https://docs.aws.amazon.com/databrew/latest/dg/API_CreateRecipe.html
        pass

    def delete_recipe_version(self) -> str:
        # https://docs.aws.amazon.com/databrew/latest/dg/API_DeleteRecipeVersion.html
        pass

    def _get_path(self) -> str:
        pass

    def list_recipes(self) -> str:
        # https://docs.aws.amazon.com/databrew/latest/dg/API_ListRecipes.html
        pass

    def list_recipe_versions(self) -> str:
        # https://docs.aws.amazon.com/databrew/latest/dg/API_ListRecipeVersions.html
        pass

    def publish_recipe(self) -> str:
        pass

    def update_recipe(self) -> str:
        pass

    def describe_recipe(self) -> str:
        # https://docs.aws.amazon.com/databrew/latest/dg/API_DescribeRecipe.html
        pass

    # endregion

    # region Rulesets

    def create_ruleset(self) -> str:
        pass

    def update_ruleset(self) -> str:
        pass

    def describe_ruleset(self) -> str:
        pass

    def delete_ruleset(self) -> str:
        pass

    def list_rulesets(self) -> str:
        # https://docs.aws.amazon.com/databrew/latest/dg/API_ListRulesets.html
        pass

    # endregion

    # region Datasets

    def create_dataset(self) -> str:
        pass

    def list_datasets(self) -> str:
        pass

    def update_dataset(self) -> str:
        pass

    def delete_dataset(self) -> str:
        pass

    def describe_dataset(self) -> str:
        pass

    # endregion

    # region Jobs
    def list_jobs(self) -> str:
        # https://docs.aws.amazon.com/databrew/latest/dg/API_ListJobs.html
        pass

    def describe_job(self) -> str:
        pass

    def delete_job(self) -> str:
        pass

    def create_profile_job(self) -> str:
        # https://docs.aws.amazon.com/databrew/latest/dg/API_CreateProfileJob.html
        pass

    def update_profile_job(self) -> str:
        pass

    def create_recipe_job(self) -> str:
        # https://docs.aws.amazon.com/databrew/latest/dg/API_CreateRecipeJob.html
        pass

    def update_recipe_job(self) -> str:
        pass

    # endregion
