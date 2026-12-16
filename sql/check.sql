SELECT COUNT(*) AS loans, COUNT(DISTINCT l.borrower_id) AS borrowers,
       COUNT(b.borrower_id) AS matched, SUM(l.defaulted) AS defaults,
       ROUND(100.0 * AVG(l.defaulted), 2) AS observed_default_pct
FROM loans l LEFT JOIN borrowers b ON b.borrower_id = l.borrower_id;
