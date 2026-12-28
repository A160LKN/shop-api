"""order payment result unknown

Шлюз не ответил на запрос оплаты — деньги могли списаться. Отметка разрешает сразу повторить оплату
с тем же ключом и не даёт отменить заказ, пока результат не выяснен у шлюза.

Revision ID: d4b2e1c3f5a6
Revises: c3a1f0d2e4b5
Create Date: 2026-12-28 12:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd4b2e1c3f5a6'
down_revision: Union[str, Sequence[str], None] = 'c3a1f0d2e4b5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('orders', sa.Column('payment_unknown', sa.Boolean(), server_default=sa.false(), nullable=False))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('orders', 'payment_unknown')
