from aws_cdk import (
    Stack,
    CfnOutput,
)
from constructs import Construct
from aws_cdk import aws_lambda as _lambda


class HelloCdkStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # 1) Crear una Lambda súper simple (inline)
        fn = _lambda.Function(
            self,
            "HelloWorldFunction",
            runtime=_lambda.Runtime.PYTHON_3_12,
            handler="index.handler",
            code=_lambda.Code.from_inline(
                "def handler(event, context):\n"
                "    return {\n"
                "        'statusCode': 200,\n"
                "        'headers': {'content-type': 'text/plain'},\n"
                "        'body': 'Hello World from CDK!'\n"
                "    }\n"
            ),
        )

        # 2) Crear una Function URL (pública, sin auth)
        fn_url = fn.add_function_url(
            auth_type=_lambda.FunctionUrlAuthType.NONE
        )

        # 3) Imprimir la URL como Output cuando hagas deploy
        CfnOutput(self, "FunctionUrl", value=fn_url.url)
