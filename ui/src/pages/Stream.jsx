export default function Stream(){
 const [result,setResult]=useState(null);

 return (
  <div className="grid grid-cols-3 gap-4">
    <Camera onFrame={sendFrame}/>
    <ResultCard data={result}/>
    <EventTicker/>
  </div>
 )
}

setInterval(()=>{
  if(!ws || ws.readyState!==1) return;
  const img = camRef.current.getScreenshot().split(",")[1];
  ws.send(JSON.stringify({camera_id:"GATE01", frame_base64:img}));
}, 200);   // 5 FPS (stabil & cukup)
