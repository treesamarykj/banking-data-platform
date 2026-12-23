CREATE OR REPLACE FUNCTION set_last_updated()
RETURNS TRIGGER AS $$
BEGIN
    NEW.last_updated_ts = now();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER accounts_set_last_updated
BEFORE UPDATE ON accounts
FOR EACH ROW EXECUTE FUNCTION set_last_updated();

CREATE TRIGGER customers_set_last_updated
BEFORE UPDATE ON customers
FOR EACH ROW EXECUTE FUNCTION set_last_updated();