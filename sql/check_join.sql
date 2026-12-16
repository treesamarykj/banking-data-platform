--customer_id, first_name, account_id, account_type, transaction_id, amount.
select 
    c.customer_id, c.first_name,
    a.account_id, a.account_type,
    t.transaction_id, t.amount
    from customers c 
    INNER join accounts a 
    on c.customer_id = a.customer_id
    INNER join transactions t 
    on a.account_id = t.account_id
limit 5
