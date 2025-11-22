SELECT genre, COUNT(*) FROM (
    SELECT TRIM(value) AS genre
    FROM netflix, UNNEST(string_to_array(listed_in, ',')) AS value
)
GROUP BY genre
ORDER BY COUNT(*) DESC
LIMIT 10;
