import pulumi
import pulumi_aws as aws

ami = "ami-0c02fb55956c7d316"

web_sg = aws.ec2.SecurityGroup(
    "web_sg",
    name="web-sg",
    ingress=[
        {
            "from_port": 22,
            "to_port": 22,
            "protocol": "tcp",
            "cidr_blocks": ["0.0.0.0/0"],
        },
        {
            "from_port": 80,
            "to_port": 80,
            "protocol": "tcp",
            "cidr_blocks": ["0.0.0.0/0"],
        },
    ],
)

web_server = aws.ec2.Instance(
    "web_server",
    ami=ami,
    instance_type="t2.micro",
    vpc_security_group_ids=[web_sg.id],
    tags={
        "Name": "TerraformWebServer",
    },
)

pulumi.export("instancePublicIp", web_server.public_ip)