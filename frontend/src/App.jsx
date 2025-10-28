import { useQuery } from "@tanstack/react-query"

function App() {

  const {data, isLoading, isError, error} = useQuery({
    queryKey: ["home"],
    queryFn: async () => {
      const results = await fetch("http://127.0.0.1:8000")
      return await results.json()
    }
  })

  if (isLoading)
  {
    return ( <h1>chargement ...</h1> )
  }

  if (isError)
  {
    return ( <div>
        <h1>une erreur est survenue</h1>
        <p>info: {error.message}</p>
    </div>  )
  }

  return (
    <>
    <div>
        <h1>{data.brand}</h1>
        <p>{data.slogan}</p>
        </div>
    </>
  )
}


export default App
