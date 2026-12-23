# Restore drill

Do this every quarter, and after each change of the backup set-up. Half a day is enough for a small system.

1. Pick a point in time, such as yesterday at noon. Note one record that existed then and one that was made later.
2. Start an empty machine or container. Don't restore over the live system.
3. Start a timer.
4. Restore, using only the written steps. Correct the steps wherever you had to guess.
5. Start the app against the restored data. Check the schema version, the row counts of the main tables and your two records.
6. Stop the timer.
7. Write down: date, who did it, backup used, time taken, data lost, problems.
8. Compare with your two targets: how much data you may lose, and how long you may be down (OPS-02).
9. Delete the restored copy. It holds real data.

Check these too:

- Is a copy stored in another place, under another account?
- Can a thief with your server's rights delete the backups?
- Does somebody besides you have the decryption key?
- Would you notice if the backup had failed last night?
