SELECT SUM(CASE WHEN weighted < 0 OR weighted > ead THEN 1 ELSE 0 END),
 COUNT(*)-COUNT(DISTINCT id),
 SUM(CASE WHEN ABS(weighted-(0.2*upside+0.5*baseline+0.3*downside))>0.000001 THEN 1 ELSE 0 END),
 SUM(CASE WHEN upside>baseline+0.000001 OR baseline>downside+0.000001 THEN 1 ELSE 0 END)
FROM accounts;
