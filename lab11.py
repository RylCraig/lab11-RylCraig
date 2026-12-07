# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline (write your plan here first):
    # use asyncio gather to use the double function on all the numbers at once
    # wait for the result with async until all functions are done
    
    # TODO (Part 1, async): run one async task per number that returns n * 2, all
    #   CONCURRENTLY with asyncio.gather, and return the results as a list in the same
    #   order as `numbers`.
    async def double(n):
        return n * 2
    
    return await asyncio.gather(*(double(n) for n in numbers))


async def fastest(jobs):
    # Outline:
    # start several timers at the same time, return first response

    # TODO (Part 2, async): `jobs` is a list of (label, delay) pairs. Start them all
    #   concurrently - each one just does `await asyncio.sleep(delay)` - and return the
    #   label of the FIRST job to finish. (Hint: asyncio.as_completed.)
    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label

    tasks = [asyncio.create_task(run_job(label, delay)) for label, delay in jobs]

    try: # await the first job to finish
        for finished in asyncio.as_completed(tasks):
            return await finished
        
    finally: # cancel remaining unfinished tasks
        for task in tasks:
            if not task.done():
                task.cancel()


def echo_once(host, port, message):
    # Outline:
    # open a socket connection with host,
    # send message as utf, read response

    # TODO (Part 3, sockets): open a TCP socket and connect to (host, port). Send
    #   `message` (encode it to bytes first), receive the server's reply, and return it
    #   as a string. (Hint: socket.socket, .connect, .sendall, .recv, .decode.)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((host, port))
        sock.sendall(message.encode("utf-8"))
        data = sock.recv(4096)
        return data.decode("utf-8")


def main():
    # Optional scratch space - try the async parts here, e.g.:
    print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]


if __name__ == "__main__":
    main()
