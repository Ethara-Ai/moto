"""Handles incoming appmesh requests, invokes methods, returns responses."""

import json

from moto.appmesh.utils.spec_parsing import (
    build_route_spec,
    build_virtual_node_spec,
    port_mappings_from_router_spec,
)
from moto.core.responses import BaseResponse

from .models import AppMeshBackend, appmesh_backends


class AppMeshResponse(BaseResponse):
    """Handler for AppMesh requests and responses."""

    def __init__(self) -> None:
        super().__init__(service_name="appmesh")

    @property
    def appmesh_backend(self) -> AppMeshBackend:
        """Return backend instance specific for this region."""
        pass

    def create_mesh(self) -> str:
        pass

    def update_mesh(self) -> str:
        pass

    def describe_mesh(self) -> str:
        pass

    def delete_mesh(self) -> str:
        pass

    def list_meshes(self) -> str:
        pass

    def list_tags_for_resource(self) -> str:
        params = self._get_params()
        limit = self._get_int_param("limit")
        next_token = params.get("nextToken")
        resource_arn = params.get("resourceArn")
        tags, next_token = self.appmesh_backend.list_tags_for_resource(
            limit=limit,
            next_token=next_token,
            resource_arn=resource_arn,
        )
        return json.dumps({"nextToken": next_token, "tags": tags})

    def tag_resource(self) -> str:
        params = json.loads(self.body)
        resource_arn = self._get_param("resourceArn")
        tags = params.get("tags")
        self.appmesh_backend.tag_resource(
            resource_arn=resource_arn,
            tags=tags,
        )
        return json.dumps({})

    def describe_virtual_router(self) -> str:
        pass

    def create_virtual_router(self) -> str:
        pass

    def update_virtual_router(self) -> str:
        pass

    def delete_virtual_router(self) -> str:
        pass

    def list_virtual_routers(self) -> str:
        pass

    def create_route(self) -> str:
        params = json.loads(self.body)
        client_token = params.get("clientToken")
        mesh_name = self._get_param("meshName")
        mesh_owner = self._get_param("meshOwner")
        route_name = self._get_param("routeName")
        tags = params.get("tags")
        virtual_router_name = self._get_param("virtualRouterName")
        spec = build_route_spec(params.get("spec") or {})
        route = self.appmesh_backend.create_route(
            client_token=client_token,
            mesh_name=mesh_name,
            mesh_owner=mesh_owner,
            route_name=route_name,
            spec=spec,
            tags=tags,
            virtual_router_name=virtual_router_name,
        )
        return json.dumps(route.to_dict())

    def describe_route(self) -> str:
        pass

    def update_route(self) -> str:
        pass

    def delete_route(self) -> str:
        pass

    def list_routes(self) -> str:
        pass

    def describe_virtual_node(self) -> str:
        pass

    def create_virtual_node(self) -> str:
        pass

    def update_virtual_node(self) -> str:
        pass

    def delete_virtual_node(self) -> str:
        pass

    def list_virtual_nodes(self) -> str:
        pass
