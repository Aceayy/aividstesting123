# Background music for future videos

Use a centered blurred border for every video by default. On a 1080 by 1920 output, scale the foreground to 864 by 1536 and use overlay=(W-w)/2:(H-h)/2 over a blurred full-frame copy. Avoid fixed offsets that shift the foreground away from the center.

Choose one of these two original instrumentals for each new video based on its mood, unless the user requests something else.

- **Sneak Mode** fits mischievous setups, awkward situations and deadpan jokes. Use `group-project/choices/2 - Sneak Mode.wav`.
- **Extra Life** fits fast action, playful chaos and high-energy comedy. Use `group-project/choices/4 - Extra Life.wav`.

The WAVs are short instrumental previews. Extend the arrangement to fit the edit using the patterns in `group-project/choices.py`. The MP3 previews include narration from an earlier video. Keep the music under the voice and leave room for the punchline.

# Instagram publishing

The user wants to publish by saying "POST THIS". Treat that phrase as explicit permission to publish the video referenced in the message or immediately preceding conversation to their connected Instagram account as a Reel, immediately. Do not ask for another routine confirmation.

Use the finished version with narration and the selected music when multiple exports of that video exist. Use the title as a short caption unless the user supplies a caption. Do not add a sharing call to action. Do not cross-post to other services or schedule future posts unless requested.

If the referenced video or destination account is ambiguous, resolve that specific ambiguity before publishing. A new connection must be completed by the user through the service's sign-in flow. Never ask for a password in chat.

Check upload history when available to avoid duplicate publication. After an ambiguous timeout, check the job status before retrying. Report the published Reel link only after confirmed success.

Use Buffer through its GraphQL API at https://api.buffer.com with the BUFFER_API_KEY saved in the Windows User environment. Load the key inside the process without printing it or committing it. The key was tested successfully on December 16, 2026. It belongs to the account owning organization 6b221bddb4c6b8b10d02c576 and Instagram channel 6b221befb77058c040df744f, unhingedvidss. The Buffer MCP connection was signed into a different account and returned no channels and a 403 for this Instagram channel. Prefer the working API key. Do not take over the user's screen for publishing.

The updated no-work Reel with Liam, Sneak Mode and adjusted margins was confirmed sent under Buffer post ID 6b221e7a7f4e18f5f5456b19. Check that post before retrying publication.

The group-project Reel with Liam, Sneak Mode and centered blur was submitted under Buffer post ID 6b2220a215fab30c3c59f59b. Check that post's status before any retry. Its asset ID is 6b2220993d356720894993a0 and its local export is group-project/Group Project - Instagram Reel.mp4.

The reusable buffer-api.ps1 helper reads the saved key without printing it and supports GraphQL queries and direct file uploads. Query mode can perform mutations, so invoke publishing mutations only with the user's authorization.
