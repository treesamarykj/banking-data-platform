select count(*)
from customers c
left join accounts a on c.customer_id = a.customer_id
where a.account_id is null;