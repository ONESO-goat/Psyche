#pragma once

#include <string>
#include <unordered_map>
#include <any>
#include <string_view>
#include <optional>
from pydantic import BaseModel
from enum import StrEnum

class Name(BaseModel):
    first:str
    middle:str 
    last:str 


class Group(StrEnum):
    USER = "user"
    LINX = "linx"
    GENERAL = "general"
    MANAGER = "manager"


class SqlFiles(StrEnum):
    users = "user.sql"
    GLINX = "GLINX.sql"
    settings = "settings.sql"
    rosalina = "rosalina.sql"


class User(BaseModel):
    user_id: str


class LinxAgent(BaseModel):
    id_: str
    brain_id: str
    
    niche_id: str
    type: Group

    name: Name

    valuation: float
    ownerId: str
    ownerType: str

    #std::unordered_map< std::string, std::any> memories;




class GeneralAgent(BaseModel):
    brain_id: str
    
    general_id: str
    niche_id: str
    type: str
    domain: str

    valuation: float

    creatorId: str



