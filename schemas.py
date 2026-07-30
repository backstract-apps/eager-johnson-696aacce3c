from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Clients(BaseModel):
    user_id: int
    name: str
    email: Optional[str]=None
    phone: Optional[str]=None
    company: Optional[str]=None
    billing_address: Optional[str]=None
    city: Optional[str]=None
    state_code: Optional[str]=None
    zip: Optional[str]=None
    country: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadClients(BaseModel):
    user_id: int
    name: str
    email: Optional[str]=None
    phone: Optional[str]=None
    company: Optional[str]=None
    billing_address: Optional[str]=None
    city: Optional[str]=None
    state_code: Optional[str]=None
    zip: Optional[str]=None
    country: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class InvoiceItems(BaseModel):
    invoice_id: int
    description: str
    quantity: Optional[float]=None
    unit_price: Optional[float]=None
    tax_rate: Optional[float]=None
    amount: Optional[float]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadInvoiceItems(BaseModel):
    invoice_id: int
    description: str
    quantity: Optional[float]=None
    unit_price: Optional[float]=None
    tax_rate: Optional[float]=None
    amount: Optional[float]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Invoices(BaseModel):
    user_id: int
    client_id: int
    invoice_number: Optional[str]=None
    status: Optional[str]=None
    issue_date_dt: Optional[Any]=None
    due_date_dt: Optional[Any]=None
    subtotal: Optional[float]=None
    tax_amount: Optional[float]=None
    discount_amount: Optional[float]=None
    total: Optional[float]=None
    notes: Optional[str]=None
    payment_terms: Optional[str]=None
    viewed_at_dt: Optional[Any]=None
    sent_at_dt: Optional[Any]=None
    paid_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadInvoices(BaseModel):
    user_id: int
    client_id: int
    invoice_number: Optional[str]=None
    status: Optional[str]=None
    issue_date_dt: Optional[Any]=None
    due_date_dt: Optional[Any]=None
    subtotal: Optional[float]=None
    tax_amount: Optional[float]=None
    discount_amount: Optional[float]=None
    total: Optional[float]=None
    notes: Optional[str]=None
    payment_terms: Optional[str]=None
    viewed_at_dt: Optional[Any]=None
    sent_at_dt: Optional[Any]=None
    paid_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    invoice_id: int
    user_id: int
    amount: float
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    payment_date_dt: Optional[Any]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPayments(BaseModel):
    invoice_id: int
    user_id: int
    amount: float
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    payment_date_dt: Optional[Any]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    business_name: Optional[str]=None
    business_type: Optional[str]=None
    country: Optional[str]=None
    email: Optional[str]=None
    logo_url: Optional[str]=None
    invoice_prefix: Optional[str]=None
    default_currency: Optional[str]=None
    default_tax_rate: Optional[float]=None
    default_payment_terms: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    business_name: Optional[str]=None
    business_type: Optional[str]=None
    country: Optional[str]=None
    email: Optional[str]=None
    logo_url: Optional[str]=None
    invoice_prefix: Optional[str]=None
    default_currency: Optional[str]=None
    default_tax_rate: Optional[float]=None
    default_payment_terms: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    full_name: Optional[str]=None
    business_name: Optional[str]=None
    business_type: Optional[str]=None
    country: Optional[str]=None
    email: Optional[str]=None
    logo_url: Optional[str]=None
    invoice_prefix: Optional[str]=None
    default_currency: Optional[str]=None
    default_tax_rate: Optional[Any]=None
    default_payment_terms: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    full_name: Optional[str]=None
    business_name: Optional[str]=None
    business_type: Optional[str]=None
    country: Optional[str]=None
    email: Optional[str]=None
    logo_url: Optional[str]=None
    invoice_prefix: Optional[str]=None
    default_currency: Optional[str]=None
    default_tax_rate: Optional[Any]=None
    default_payment_terms: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInvoices(BaseModel):
    user_id: Union[int, float] = Field(...)
    client_id: Union[int, float] = Field(...)
    invoice_number: Optional[str]=None
    status: Optional[str]=None
    issue_date_dt: Optional[str]=None
    due_date_dt: Optional[str]=None
    subtotal: Optional[Any]=None
    tax_amount: Optional[Any]=None
    discount_amount: Optional[Any]=None
    total: Optional[Any]=None
    notes: Optional[str]=None
    payment_terms: Optional[str]=None
    viewed_at_dt: Optional[str]=None
    sent_at_dt: Optional[str]=None
    paid_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutInvoicesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    client_id: Union[int, float] = Field(...)
    invoice_number: Optional[str]=None
    status: Optional[str]=None
    issue_date_dt: Optional[str]=None
    due_date_dt: Optional[str]=None
    subtotal: Optional[Any]=None
    tax_amount: Optional[Any]=None
    discount_amount: Optional[Any]=None
    total: Optional[Any]=None
    notes: Optional[str]=None
    payment_terms: Optional[str]=None
    viewed_at_dt: Optional[str]=None
    sent_at_dt: Optional[str]=None
    paid_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    invoice_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    amount: Any = Field(...)
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    payment_date_dt: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: str = Field(..., max_length=100)
    invoice_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    amount: Any = Field(...)
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    payment_date_dt: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInvoiceItems(BaseModel):
    invoice_id: Union[int, float] = Field(...)
    description: str = Field(..., max_length=100)
    quantity: Optional[Any]=None
    unit_price: Optional[Any]=None
    tax_rate: Optional[Any]=None
    amount: Optional[Any]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostClients(BaseModel):
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    email: Optional[str]=None
    phone: Optional[str]=None
    company: Optional[str]=None
    billing_address: Optional[str]=None
    city: Optional[str]=None
    state_code: Optional[str]=None
    zip: Optional[str]=None
    country: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    email: Optional[str]=None
    phone: Optional[str]=None
    company: Optional[str]=None
    billing_address: Optional[str]=None
    city: Optional[str]=None
    state_code: Optional[str]=None
    zip: Optional[str]=None
    country: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutInvoiceItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    invoice_id: Union[int, float] = Field(...)
    description: str = Field(..., max_length=100)
    quantity: Optional[Any]=None
    unit_price: Optional[Any]=None
    tax_rate: Optional[Any]=None
    amount: Optional[Any]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInvoicesIdQueryParams(BaseModel):
    """Query parameter validation for get_invoices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInvoicesIdQueryParams(BaseModel):
    """Query parameter validation for delete_invoices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInvoiceItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_invoice_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetClientsIdQueryParams(BaseModel):
    """Query parameter validation for get_clients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteClientsIdQueryParams(BaseModel):
    """Query parameter validation for delete_clients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInvoiceItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_invoice_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
