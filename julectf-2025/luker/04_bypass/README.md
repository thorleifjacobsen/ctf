# bypass

Can you bypass security and access Santa's packet database?

[🔗 https://bypass.julec.tf](https://bypass.julec.tf)

[⬇️ bypass.zip](./bypass.zip)

# Writeup

Saw the react app and saw the middleware used

```javascript
import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

const isAuthenticated = false

export function middleware(request: NextRequest) {
  if (request.nextUrl.pathname.startsWith('/protected')) {
    if (!isAuthenticated) {
      console.log('Auth failed - redirecting to /')      
      return NextResponse.redirect(new URL('/', request.url))
    }
  }
  return NextResponse.next()
}

// Protect these paths
export const config = {
  matcher: ['/protected/:path*'],
} 
```

I have no means of changing `isAuthenticated` to true so I need to find a way to bypass the middleware. After a quick google for `react bypass exploit` I found a few pages talking about CVE-2025-29927.

The POC's I found shows that I could bypass the middleware by adding the header `x-middleware-subrequest` to our request.

A quick burpsuite request gave me the flag:

![alt text](./assets/burp.png)

Or in the browser:

![bypass](./assets/web.png)

By curiousity I see that x-middleware-subrequests is a internal header used by Next.js to identify requests that are made from the middleware itself. It adds the middleware name as a value seperated by `:` and if a middleware see that request with its own name it mean it has already passed the middleware and should not be processed again.

The middleware as shown here is named `middleware` so adding that value to the header makes the middleware think we have already passed it.

# Flag

```
JUL{wAtcH_oUt_foR_MIDDLEWARE_BYPASS__CVE-2025-29927}
```