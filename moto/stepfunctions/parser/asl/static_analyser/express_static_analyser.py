from moto.stepfunctions.parser.asl.antlr.runtime.ASLParser import ASLParser
from moto.stepfunctions.parser.asl.component.state.exec.state_task.service.resource import (
    ActivityResource,
    Resource,
    ResourceCondition,
    ServiceResource,
)
from moto.stepfunctions.parser.asl.static_analyser.static_analyser import StaticAnalyser


class ExpressStaticAnalyser(StaticAnalyser):
    def visitResource_decl(self, ctx: ASLParser.Resource_declContext) -> None:
        # TODO add resource path to the error messages.

        pass
