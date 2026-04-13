"""AppMeshBackend class with methods for supported APIs."""

from typing import Literal, Optional, Union

from moto.appmesh.dataclasses.mesh import (
    Mesh,
    MeshSpec,
)
from moto.appmesh.dataclasses.route import Route, RouteMetadata, RouteSpec
from moto.appmesh.dataclasses.shared import Metadata
from moto.appmesh.dataclasses.virtual_node import (
    VirtualNode,
    VirtualNodeMetadata,
    VirtualNodeSpec,
)
from moto.appmesh.dataclasses.virtual_router import (
    PortMapping,
    VirtualRouter,
    VirtualRouterSpec,
)
from moto.appmesh.exceptions import (
    MeshNotFoundError,
    MeshOwnerDoesNotMatchError,
    ResourceNotFoundError,
    RouteNameAlreadyTakenError,
    RouteNotFoundError,
    VirtualNodeNameAlreadyTakenError,
    VirtualNodeNotFoundError,
    VirtualRouterNameAlreadyTakenError,
    VirtualRouterNotFoundError,
)
from moto.core.base_backend import BackendDict, BaseBackend
from moto.utilities.paginator import paginate

PAGINATION_MODEL = {
    "list_meshes": {
        "input_token": "next_token",
        "limit_key": "limit",
        "limit_default": 100,
        "unique_attribute": "meshName",
    },
    "list_tags_for_resource": {
        "input_token": "next_token",
        "limit_key": "limit",
        "limit_default": 100,
        "unique_attribute": ["key", "value"],
    },
    "list_virtual_routers": {
        "input_token": "next_token",
        "limit_key": "limit",
        "limit_default": 100,
        "unique_attribute": "virtualRouterName",
    },
    "list_routes": {
        "input_token": "next_token",
        "limit_key": "limit",
        "limit_default": 100,
        "unique_attribute": "route_name",
    },
    "list_virtual_nodes": {
        "input_token": "next_token",
        "limit_key": "limit",
        "limit_default": 100,
        "unique_attribute": "virtual_node_name",
    },
}


class AppMeshBackend(BaseBackend):
    """Implementation of AppMesh APIs."""

    def __init__(self, region_name: str, account_id: str) -> None:
        super().__init__(region_name, account_id)
        self.meshes: dict[str, Mesh] = {}

    def _validate_mesh(self, mesh_name: str, mesh_owner: Optional[str]) -> None:
        if mesh_name not in self.meshes:
            raise MeshNotFoundError(mesh_name=mesh_name)
        if (
            mesh_owner is not None
            and self.meshes[mesh_name].metadata.mesh_owner != mesh_owner
        ):
            raise MeshOwnerDoesNotMatchError(mesh_name, mesh_owner)

    def _check_virtual_node_validity(
        self,
        mesh_name: str,
        mesh_owner: Optional[str],
        virtual_node_name: str,
    ) -> None:
        pass

    def _check_virtual_node_availability(
        self,
        mesh_name: str,
        mesh_owner: Optional[str],
        virtual_node_name: str,
    ) -> None:
        pass

    def _check_router_availability(
        self,
        mesh_name: str,
        mesh_owner: Optional[str],
        virtual_router_name: str,
    ) -> None:
        pass

    def _check_router_validity(
        self,
        mesh_name: str,
        mesh_owner: Optional[str],
        virtual_router_name: str,
    ) -> None:
        self._validate_mesh(mesh_name=mesh_name, mesh_owner=mesh_owner)
        if virtual_router_name not in self.meshes[mesh_name].virtual_routers:
            raise VirtualRouterNotFoundError(
                virtual_router_name=virtual_router_name, mesh_name=mesh_name
            )
        return

    def _check_route_validity(
        self,
        mesh_name: str,
        mesh_owner: Optional[str],
        virtual_router_name: str,
        route_name: str,
    ) -> None:
        pass

    def _check_route_availability(
        self,
        mesh_name: str,
        mesh_owner: Optional[str],
        virtual_router_name: str,
        route_name: str,
    ) -> None:
        self._check_router_validity(
            mesh_name=mesh_name,
            mesh_owner=mesh_owner,
            virtual_router_name=virtual_router_name,
        )
        if (
            route_name
            in self.meshes[mesh_name].virtual_routers[virtual_router_name].routes
        ):
            raise RouteNameAlreadyTakenError(
                mesh_name=mesh_name,
                virtual_router_name=virtual_router_name,
                route_name=route_name,
            )
        return

    def create_mesh(
        self,
        client_token: Optional[str],
        mesh_name: str,
        egress_filter_type: Optional[str],
        ip_preference: Optional[str],
        tags: Optional[list[dict[str, str]]],
    ) -> Mesh:
        pass

    def update_mesh(
        self,
        client_token: Optional[str],
        mesh_name: str,
        egress_filter_type: Optional[str],
        ip_preference: Optional[str],
    ) -> Mesh:
        pass

    def describe_mesh(self, mesh_name: str, mesh_owner: Optional[str]) -> Mesh:
        pass

    def delete_mesh(self, mesh_name: str) -> Mesh:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def list_meshes(self) -> list[dict[str, Union[str, int]]]:
        pass

    def _get_resource_with_arn(
        self, resource_arn: str
    ) -> Union[Mesh, VirtualRouter, Route, VirtualNode]:
        for mesh in self.meshes.values():
            if mesh.metadata.arn == resource_arn:
                return mesh
            for virtual_router in mesh.virtual_routers.values():
                if virtual_router.metadata.arn == resource_arn:
                    return virtual_router
                for route in virtual_router.routes.values():
                    if route.metadata.arn == resource_arn:
                        return route
            for virtual_node in mesh.virtual_nodes.values():
                if virtual_node.metadata.arn == resource_arn:
                    return virtual_node
        raise ResourceNotFoundError(resource_arn)

    @paginate(pagination_model=PAGINATION_MODEL)  # type: ignore
    def list_tags_for_resource(self, resource_arn: str) -> list[dict[str, str]]:
        return self._get_resource_with_arn(resource_arn=resource_arn).tags

    def tag_resource(self, resource_arn: str, tags: list[dict[str, str]]) -> None:
        if len(tags) > 0:
            resource = self._get_resource_with_arn(resource_arn=resource_arn)
            resource.tags.extend(tags)
        return

    def describe_virtual_router(
        self, mesh_name: str, mesh_owner: Optional[str], virtual_router_name: str
    ) -> VirtualRouter:
        pass

    def create_virtual_router(
        self,
        client_token: str,
        mesh_name: str,
        mesh_owner: Optional[str],
        port_mappings: list[PortMapping],
        tags: Optional[list[dict[str, str]]],
        virtual_router_name: str,
    ) -> VirtualRouter:
        pass

    def update_virtual_router(
        self,
        client_token: str,
        mesh_name: str,
        mesh_owner: Optional[str],
        port_mappings: list[PortMapping],
        virtual_router_name: str,
    ) -> VirtualRouter:
        pass

    def delete_virtual_router(
        self, mesh_name: str, mesh_owner: Optional[str], virtual_router_name: str
    ) -> VirtualRouter:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def list_virtual_routers(
        self, mesh_name: str, mesh_owner: Optional[str]
    ) -> list[dict[str, Union[str, int]]]:
        pass

    def create_route(
        self,
        client_token: Optional[str],
        mesh_name: str,
        mesh_owner: Optional[str],
        route_name: str,
        spec: RouteSpec,
        tags: Optional[list[dict[str, str]]],
        virtual_router_name: str,
    ) -> Route:
        self._check_route_availability(
            mesh_name=mesh_name,
            mesh_owner=mesh_owner,
            route_name=route_name,
            virtual_router_name=virtual_router_name,
        )
        owner = mesh_owner or self.meshes[mesh_name].metadata.mesh_owner
        metadata = RouteMetadata(
            arn=f"arn:aws:appmesh:{self.region_name}:{self.account_id}:mesh/{mesh_name}/virtualRouter/{virtual_router_name}/route/{route_name}",
            mesh_name=mesh_name,
            mesh_owner=owner,
            resource_owner=owner,
            route_name=route_name,
            virtual_router_name=virtual_router_name,
        )
        route = Route(
            mesh_name=mesh_name,
            mesh_owner=owner,
            metadata=metadata,
            route_name=route_name,
            spec=spec,
            tags=tags or [],
            virtual_router_name=virtual_router_name,
        )
        self.meshes[mesh_name].virtual_routers[virtual_router_name].routes[
            route_name
        ] = route
        return route

    def describe_route(
        self,
        mesh_name: str,
        mesh_owner: Optional[str],
        route_name: str,
        virtual_router_name: str,
    ) -> Route:
        pass

    def update_route(
        self,
        client_token: Optional[str],
        mesh_name: str,
        mesh_owner: Optional[str],
        route_name: str,
        spec: RouteSpec,
        virtual_router_name: str,
    ) -> Route:
        pass

    def delete_route(
        self,
        mesh_name: str,
        mesh_owner: Optional[str],
        route_name: str,
        virtual_router_name: str,
    ) -> Route:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def list_routes(
        self,
        mesh_name: str,
        mesh_owner: Optional[str],
        virtual_router_name: str,
    ) -> list[RouteMetadata]:
        pass

    def describe_virtual_node(
        self, mesh_name: str, mesh_owner: Optional[str], virtual_node_name: str
    ) -> VirtualNode:
        pass

    def create_virtual_node(
        self,
        client_token: Optional[str],
        mesh_name: str,
        mesh_owner: Optional[str],
        spec: VirtualNodeSpec,
        tags: Optional[list[dict[str, str]]],
        virtual_node_name: str,
    ) -> VirtualNode:
        pass

    def update_virtual_node(
        self,
        client_token: Optional[str],
        mesh_name: str,
        mesh_owner: Optional[str],
        spec: VirtualNodeSpec,
        virtual_node_name: str,
    ) -> VirtualNode:
        pass

    def delete_virtual_node(
        self, mesh_name: str, mesh_owner: Optional[str], virtual_node_name: str
    ) -> VirtualNode:
        pass

    @paginate(pagination_model=PAGINATION_MODEL)
    def list_virtual_nodes(
        self,
        mesh_name: str,
        mesh_owner: Optional[str],
    ) -> list[VirtualNodeMetadata]:
        pass


appmesh_backends = BackendDict(AppMeshBackend, "appmesh")
