from pathlib import Path

import pytest

from betterproto2_compiler.lib.google.protobuf import DescriptorProto, FileDescriptorProto, SourceCodeInfo
from betterproto2_compiler.lib.google.protobuf.compiler import CodeGeneratorRequest
from betterproto2_compiler.plugin.parser import generate_code


def test_generated_file_names_use_forward_slashes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    proto = FileDescriptorProto(
        name="example.proto",
        package="example.v1",
        syntax="proto3",
        source_code_info=SourceCodeInfo(),
        message_type=[DescriptorProto(name="Example")],
    )
    request = CodeGeneratorRequest(file_to_generate=[proto.name], proto_file=[proto])

    names = {file.name for file in generate_code(request).file}

    assert "example/v1/__init__.py" in names
    assert "example/__init__.py" in names
