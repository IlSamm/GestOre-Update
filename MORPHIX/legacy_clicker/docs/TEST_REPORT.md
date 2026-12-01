# Test report — Alpha 0.1

6 unit test methods passed: standard variants, image variants (including silhouette), dimensions, 3MF archive/XML, STL reimport, invalid input. Each tested mesh checked for closed edges, consistent winding, positive volume. Runtime rejects meshes with inconsistent or non-paired edges; this is not a general self-intersection or printability guarantee.

Browser smoke test: direct navigation blocked by sandbox browser policy, so actual HTML/CSS/JS was loaded inline in Chromium and fetch bridged to the running local Python HTTP API. Initial generation, image upload, portachiavi, export download, JSON save/reopen, exploded mode and 390 px viewport width passed; no JS errors observed. Not a full cross-browser or production deployment test. The viewer uses a simplified painter's algorithm, not depth-buffered WebGL, and may have rendering artifacts. Mesh exports are independent of viewer.

Pending: direct navigation on user device, Bambu Studio import, AMS mapping, slicing, fit and physical tests. No printer or switch accessed. No remote GitHub repo created.
