"""create tables

Revision ID: 313a206442f4
Revises: 
Create Date: 2026-03-18 07:32:57.913278

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '313a206442f4'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade():

    op.create_table(
        "fact_sales",
        sa.Column("customer_id", sa.BigInteger(), nullable=False),
        sa.Column("product_id", sa.BigInteger(), nullable=False),
        sa.Column("qty", sa.Integer()),
        sa.Column("placed_at", sa.TIMESTAMP(timezone=True)),
        sa.Column("updated_at", sa.TIMESTAMP(timezone=True))
    )

    op.create_table(
        "dim_customers",
        sa.Column("id", sa.BigInteger(), primary_key=True),
        sa.Column("name", sa.String()),
        sa.Column("birth_date", sa.TIMESTAMP(timezone=True)),
        sa.Column("country", sa.String()),
        sa.Column("updated_at", sa.TIMESTAMP(timezone=True))
    )

    op.create_table(
        "dim_products",
        sa.Column("id", sa.BigInteger(), primary_key=True),
        sa.Column("name", sa.String()),
        sa.Column("company", sa.String()),
        sa.Column("price", sa.Float),
        sa.Column("country", sa.String()),
        sa.Column("updated_at", sa.TIMESTAMP(timezone=True))
    )


def downgrade():

    op.drop_table("fact_sales")
    op.drop_table("dim_products")
    op.drop_table("dim_customers")