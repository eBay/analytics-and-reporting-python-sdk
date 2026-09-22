# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .error_parameter_v3 import ErrorParameterV3

@dataclass
class ErrorDetailV3(AdditionalDataHolder, Parsable):
    """
    This type defines the fields that can be returned in an error.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Identifies whether the error was in the REQUEST or happened when running the APPLICATION.
    category: Optional[str] = None
    # The primary system where the error occurred. This is relevant for application errors. For Analytics errors, it always has the value <code>API_ANALYTICS</code>.
    domain: Optional[str] = None
    # A positive integer that uniquely identifies the specific error condition that occurred. Your application can use error codes as identifiers in your customized error-handling algorithms. Traffic report error IDs range from 50001 to 50500.
    error_id: Optional[int] = None
    # Identifies specific request elements associated with the error, if any. inputRefId's response is format specific. For JSON, use <i>JSONPath</i> notation.
    input_ref_ids: Optional[list[str]] = None
    # A more detailed explanation of the error than given in the <code>message</code> error field.
    long_message: Optional[str] = None
    # Information on how to correct the problem, in the end user's terms and language where applicable. Its value is at most 50 characters long. If applicable, the value is localized in the end user's requested locale.
    message: Optional[str] = None
    # Identifies specific response elements associated with the error, if any. Path format is the same as <code>inputRefId</code>.
    output_ref_ids: Optional[list[str]] = None
    # This optional list of name/value pairs that contain context-specific <code>ErrorParameter</code> objects, with each item in the list being a parameter (or input field name) that caused an error condition. Each <code>ErrorParameter</code> object consists of two fields, a <code>name</code> and a <code>value</code>.
    parameters: Optional[list[ErrorParameterV3]] = None
    # If present, indicates which subsystem in which the error occurred.
    subdomain: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ErrorDetailV3:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ErrorDetailV3
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ErrorDetailV3()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .error_parameter_v3 import ErrorParameterV3

        from .error_parameter_v3 import ErrorParameterV3

        fields: dict[str, Callable[[Any], None]] = {
            "category": lambda n : setattr(self, 'category', n.get_str_value()),
            "domain": lambda n : setattr(self, 'domain', n.get_str_value()),
            "errorId": lambda n : setattr(self, 'error_id', n.get_int_value()),
            "inputRefIds": lambda n : setattr(self, 'input_ref_ids', n.get_collection_of_primitive_values(str)),
            "longMessage": lambda n : setattr(self, 'long_message', n.get_str_value()),
            "message": lambda n : setattr(self, 'message', n.get_str_value()),
            "outputRefIds": lambda n : setattr(self, 'output_ref_ids', n.get_collection_of_primitive_values(str)),
            "parameters": lambda n : setattr(self, 'parameters', n.get_collection_of_object_values(ErrorParameterV3)),
            "subdomain": lambda n : setattr(self, 'subdomain', n.get_str_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_str_value("category", self.category)
        writer.write_str_value("domain", self.domain)
        writer.write_int_value("errorId", self.error_id)
        writer.write_collection_of_primitive_values("inputRefIds", self.input_ref_ids)
        writer.write_str_value("longMessage", self.long_message)
        writer.write_str_value("message", self.message)
        writer.write_collection_of_primitive_values("outputRefIds", self.output_ref_ids)
        writer.write_collection_of_object_values("parameters", self.parameters)
        writer.write_str_value("subdomain", self.subdomain)
        writer.write_additional_data_value(self.additional_data)
    

