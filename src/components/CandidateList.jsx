function CandidateList({ candidates }) {
  if (!candidates || candidates.length === 0) {
    return (
      <div className="mt-8 text-center text-gray-600">
        No candidates analyzed yet.
      </div>
    );
  }

  return (
    <div className="mt-10 overflow-x-auto">

      <h2 className="text-3xl font-bold mb-5">
        Candidate Ranking
      </h2>

      <table className="w-full border-collapse shadow-lg">

        <thead className="bg-blue-700 text-white">

          <tr>
            <th className="p-3">Rank</th>
            <th>Candidate</th>
            <th>ATS Score</th>
            <th>Recommendation</th>
          </tr>

        </thead>

        <tbody>

          {candidates.map((c, index) => {

            let recommendation = "Rejected";

            if (c.score >= 80)
              recommendation = "Highly Recommended";
            else if (c.score >= 60)
              recommendation = "Recommended";

            return (

              <tr
                key={index}
                className="text-center border-b hover:bg-gray-100"
              >

                <td className="p-3">
                  {index === 0 ? "🥇"
                    : index === 1 ? "🥈"
                    : index === 2 ? "🥉"
                    : index + 1}
                </td>

                <td>{c.candidate}</td>

                <td>{Number(c.score).toFixed(2)}%</td>

                <td>{recommendation}</td>

              </tr>

            );

          })}

        </tbody>

      </table>

    </div>
  );
}

export default CandidateList;