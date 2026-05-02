from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductVariants(BaseModel):
    product_id: Optional[Union[int, float]]=None
    weight_grams: Optional[Union[int, float]]=None
    price: Optional[float]=None
    stock_quantity: Optional[Union[int, float]]=None


class ReadProductVariants(BaseModel):
    product_id: Optional[Union[int, float]]=None
    weight_grams: Optional[Union[int, float]]=None
    price: Optional[float]=None
    stock_quantity: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    total_amount: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    total_amount: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: Optional[Union[int, float]]=None
    product_variant_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[float]=None


class ReadOrderItems(BaseModel):
    order_id: Optional[Union[int, float]]=None
    product_variant_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[float]=None
    class Config:
        from_attributes = True




class PostProducts(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    description: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProductVariants(BaseModel):
    product_id: Optional[Union[int, float]]=None
    weight_grams: Optional[Union[int, float]]=None
    price: Optional[Any]=None
    stock_quantity: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutProductVariantsId(BaseModel):
    id: Union[int, float] = Field(...)
    product_id: Optional[Union[int, float]]=None
    weight_grams: Optional[Union[int, float]]=None
    price: Optional[Any]=None
    stock_quantity: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    total_amount: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    total_amount: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Optional[Union[int, float]]=None
    product_variant_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[Any]=None

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    order_id: Optional[Union[int, float]]=None
    product_variant_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductVariantsIdQueryParams(BaseModel):
    """Query parameter validation for get_product_variants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductVariantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_variants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
