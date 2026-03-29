import pytest

from code.finance.bank_account import BankAccount


class TestBankAccount:

    def test_initial_balance_default(self, empty_account):
        """Test account creation with default balance."""
        assert empty_account.balance == 0

    @pytest.mark.parametrize("initial, expected", [(0, 0), (100, 100), (1, 1)])
    def test_initial_balance_values(self, initial, expected):
        """Test account creation with various valid balances."""
        account = BankAccount(initial)
        assert account.balance == expected

    @pytest.mark.parametrize("bad_balance", [-1, -50, -0.01])
    def test_initial_balance_negative(self, bad_balance):
        """Test that negative initial balance raises error."""
        with pytest.raises(ValueError, match="Initial balance cannot be negative"):
            BankAccount(bad_balance)

    def test_deposit_positive_amount(self, funded_account):
        """Test depositing positive amount."""
        new_balance = funded_account.deposit(50)
        assert new_balance == 150
        assert funded_account.balance == 150

    @pytest.mark.parametrize("amount", [0, -1, -100])
    def test_deposit_non_positive_raises(self, funded_account, amount):
        """Deposit must be strictly positive."""
        with pytest.raises(ValueError, match="Deposit amount must be positive"):
            funded_account.deposit(amount)

    def test_withdraw_valid_amount(self, funded_account):
        """Test withdrawing valid amount."""
        new_balance = funded_account.withdraw(30)
        assert new_balance == 70
        assert funded_account.balance == 70

    @pytest.mark.parametrize("amount", [0, -5])
    def test_withdraw_non_positive_raises(self, funded_account, amount):
        """Withdrawal amount must be strictly positive."""
        with pytest.raises(ValueError, match="Withdrawal amount must be positive"):
            funded_account.withdraw(amount)

    def test_withdraw_insufficient_funds(self):
        """Test that withdrawing more than balance raises error."""
        account = BankAccount(50)
        with pytest.raises(ValueError, match="Insufficient funds"):
            account.withdraw(100)

    def test_transfer_between_accounts(self, transfer_pair):
        """Test transferring money between accounts."""
        account1, account2 = transfer_pair
        account1.transfer(30, account2)
        assert account1.balance == 70
        assert account2.balance == 80

    def test_transfer_insufficient_funds(self, transfer_pair):
        """Transfer fails if source cannot cover amount; balances unchanged."""
        account1, account2 = transfer_pair
        with pytest.raises(ValueError, match="Insufficient funds"):
            account1.transfer(500, account2)
        assert account1.balance == 100
        assert account2.balance == 50

    def test_transfer_invalid_target(self, funded_account):
        """Test that transferring to invalid target raises error."""
        with pytest.raises(TypeError, match="Target must be a BankAccount instance"):
            funded_account.transfer(50, "not_an_account")
