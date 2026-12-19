# Code conventions

- Look for an existing implementation first. Compare ordering, duplicates, empty inputs, permissions and failure behavior. Share matching behavior. Cover important differences in tests.
- Trace API changes from the actual request through the server to web and mobile clients. Authorize each operation on the server. Return only allowed fields. Regenerate clients after schema changes.
- Use existing components and translations. Distinguish loading, empty results and failed reads. Keep server errors visible when focus leaves a field. Revalidate after an edit.
- Exercise a repeated write after losing the confirmation. Use two connections to test concurrency. Check that a late response or cleanup cannot overwrite newer data.
- For streams, try a disconnect and an error midway through a message. Close only the affected subscription. Check what the user sees, what the tool receives and what enters the log.
- Write a test that catches the original bug. Run it on both builds. Check that the normal project command actually runs it.
