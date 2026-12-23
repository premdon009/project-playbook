# Publish a private repo safely

Everything you ever committed becomes public, not only the current files.

1. **Decide what must not appear:** names of customers, colleagues, other projects, machines, folders, internal addresses. Put the words in a list *outside* the repo, because the list itself gives them away.
2. **Search the files and the history** for these words: file contents, file names, commit messages, author names and email addresses, branch and tag names.

   ```bash
   git log --all --format='%an <%ae> %cn <%ce>' | sort -u
   git log --all -p | grep -n -i -F -f ~/private-words.txt
   ```

3. **Scan the whole history for secrets.** Rotate everything that turns up, even if you also remove it.
4. **If the history isn't clean,** start a new repo from the cleaned files. That is safer than rewriting, since old commits may stay reachable.
5. **Use the no-reply email address** of your code host for commits.
6. **Check licences:** of your own work, and of any text, image, font or code you copied in.
7. **Push it as private first.** Let CI pass, and read the files on the website as a stranger would.
8. **Look at the rest:** issues, pull requests, wiki, releases, CI logs and artifacts become public too.
9. **Switch it to public,** then open it in a private browser window.
10. **Protect the main branch,** turn on private vulnerability reporting, and keep the word check as a pre-push hook (SEC-18).
