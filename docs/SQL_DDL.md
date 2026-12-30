## SQL DDL

```sql
USE cash_flow;

CREATE TABLE accounts (
    id INT NOT NULL AUTO_INCREMENT,
    company INT NOT NULL,
    name VARCHAR(255) NOT NULL,
    balance DECIMAL(14, 2) NOT NULL DEFAULT 0.00,
    created_at DATETIME NOT NULL,
    PRIMARY KEY (id),
    INDEX idx_accounts_company (company)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE categories (
    id INT NOT NULL AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    is_default BOOLEAN NOT NULL DEFAULT FALSE,
    company INT NOT NULL,
    created_at DATETIME NOT NULL,
    PRIMARY KEY (id),
    INDEX idx_categories_company (company)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE transactions (
    id INT NOT NULL AUTO_INCREMENT,
    transaction_type INT NOT NULL,
    transaction_descript VARCHAR(255) NOT NULL,
    amount DECIMAL(14, 2) NOT NULL DEFAULT 0.00,
    transaction_date DATE NOT NULL,
    account INT NOT NULL,
    category INT NOT NULL,
    is_paid BOOLEAN NOT NULL DEFAULT FALSE,
    company INT NOT NULL DEFAULT 0,
    is_recurring BOOLEAN NOT NULL DEFAULT FALSE,
    recurrence_in_days INT NULL,
    comments TEXT,
    created_at DATETIME NOT NULL,
    PRIMARY KEY (id),
    INDEX idx_transactions_company (company),
    CONSTRAINT fk_transactions_account
        FOREIGN KEY (account) REFERENCES accounts(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    CONSTRAINT fk_transactions_category
        FOREIGN KEY (category) REFERENCES categories(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```
